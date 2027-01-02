#!/usr/bin/env python3
# coding: utf-8
"""
KOBLLUX · Markov SAMPLE (BLLUE explorar / KODUX integrar/selar)

- Carrega P.json (+ opcionalmente pi.json)
- Amostra sequência de estados (ordem 1 ou 2)
- Parâmetros: temperature, top_p (nucleus), actor (BLLUE/KODUX), start, steps
- Ritmo 3-6-9-7: modula a temperatura a cada passo
- Heurística de ator:
    * BLLUE: bonus de exploração (favorece estados com π baixa)
    * KODUX: bonus de integração (favorece estados com π alta)
- Saídas: TXT e JSONL (event stream)
"""
import argparse, json, pathlib, random, time
from typing import List, Tuple


def softmax(weights: List[float], temperature: float) -> List[float]:
    # estabilidade numérica simples
    if temperature <= 0: temperature = 1e-6
    m = max(weights)
    exps = [pow(2.718281828, (w - m)/temperature) for w in weights]
    s = sum(exps)
    return [x/s for x in exps] if s>0 else [1.0/len(weights)]*len(weights)


def nucleus_sample(probs: List[float], labels: List[str], top_p: float) -> Tuple[str, float]:
    # ordena por prob desc, acumula até atingir top_p, então amostra
    idx = list(range(len(probs)))
    idx.sort(key=lambda i: probs[i], reverse=True)
    cum = 0.0
    cut = []
    for i in idx:
        cut.append(i)
        cum += probs[i]
        if cum >= max(1e-9, top_p):
            break
    # re-normaliza no conjunto cortado
    p = [probs[i] for i in cut]
    s = sum(p)
    p = [x/s for x in p] if s>0 else [1.0/len(cut)]*len(cut)
    choice = random.choices(cut, weights=p, k=1)[0]
    return labels[choice], probs[choice]


def load_P(path: str):
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    return data['rows'], data['cols'], data['P'], data.get('order', 2)


def load_pi(pi_path: str):
    try:
        with open(pi_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        rows = data.get('rows', [])
        pi = data.get('pi', [])
        # normaliza para segurança
        s = sum(pi)
        if s>0: pi = [x/s for x in pi]
        return rows, pi
    except Exception:
        return [], []


def parse_cycle(cycle: str):
    # ex: "3-6-9-7" → [3,6,9,7]
    try:
        return [int(x) for x in cycle.replace(' ', '').split('-') if x]
    except Exception:
        return [3,6,9,7]


def cycle_temp(base_temp: float, cycle_vec, step_idx: int) -> float:
    # mapeia dígitos para fator suave: 3→0.90, 6→1.05, 9→1.20, 7→1.10, etc.
    d = cycle_vec[step_idx % len(cycle_vec)]
    factor = 0.75 + 0.05*max(0, min(9, d))  # 0.75..1.2
    return max(1e-6, base_temp * factor)


def actor_bonus(actor: str, cols: List[str], pi_rows: List[str], pi_vals: List[float]):
    # retorna multiplicadores por destino (mesmo tamanho de cols)
    # mapeamos π (definida sobre rows) para prob simples por estado
    # se pi_rows são superestados "A|B", usa B como projeção
    proj = {c: 1.0/len(cols) for c in cols}
    if pi_rows and pi_vals and len(pi_rows)==len(pi_vals):
        tmp = {c:0.0 for c in cols}
        for r, pr in zip(pi_rows, pi_vals):
            if '|' in r:
                _, b = r.split('|',1)
                if b in tmp:
                    tmp[b] += pr
        s = sum(tmp.values())
        if s>0:
            proj = {k: v/s for k,v in tmp.items()}
    # bônus
    mult = []
    a = (actor or '').upper()
    if a == 'BLLUE':
        # explora → favorece π baixa
        for c in cols:
            mult.append(1.0 + 0.35*(1.0 - proj.get(c, 0.0)))
    elif a == 'KODUX':
        # integra/selar → favorece π alta
        for c in cols:
            mult.append(1.0 + 0.35*(proj.get(c, 0.0)))
    else:
        mult = [1.0]*len(cols)
    return mult


def sample_sequence(P_rows, P_cols, P, order, start, steps, actor, temperature, top_p, cycle, pi_rows, pi_vals):
    # mapa de linhas
    idx_row = {r:i for i,r in enumerate(P_rows)}

    # estado inicial
    if order == 1:
        curr = start.split('|')[-1] if start else random.choice(P_rows)
        if curr not in idx_row:
            curr = random.choice(P_rows)
        history = [curr]
        row_key = curr
    else:
        init = start if start else random.choice(P_rows)
        if init not in idx_row:
            init = random.choice(P_rows)
        history = init.split('|')
        if len(history) == 1:
            # se vier apenas um, duplica
            history = [history[0], history[0]]
        row_key = f"{history[-2]}|{history[-1]}"

    # preparação
    txt = []
    jsonl = []
    cyc = parse_cycle(cycle)

    for t in range(steps):
        i = idx_row.get(row_key)
        if i is None:
            # fallback aleatório
            i = random.randrange(len(P_rows))
            row_key = P_rows[i]
        base_probs = P[i][:]

        # bônus por ator
        mult = actor_bonus(actor, P_cols, pi_rows, pi_vals)
        base_probs = [max(0.0, p*m) for p,m in zip(base_probs, mult)]
        s = sum(base_probs)
        probs = [p/s for p in base_probs] if s>0 else [1.0/len(base_probs)]*len(base_probs)

        # modulação de temperatura por ciclo
        temp_now = cycle_temp(temperature, cyc, t)

        # para softmax, trabalhamos em espaço de log-probabilidades simples
        # usa nucleus (top-p) após softmax temperado
        tempered = softmax([math_log_safe(x) for x in probs], temp_now)
        # nucleus
        choice, rawp = nucleus_sample(tempered, P_cols, top_p)

        # grava
        event = {
            "ts": time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
            "actor": actor,
            "state": choice,
            "action": "riff" if (actor or '').upper()=="BLLUE" else "integrar",
            "note": cycle_note(t, cyc),
            "meta": {
                "row": row_key,
                "temp": round(temp_now, 4),
                "top_p": top_p,
                "p_row": round(rawp, 6)
            }
        }
        jsonl.append(event)
        txt.append(choice)

        # avança
        if order == 1:
            row_key = choice
            history = [choice]
        else:
            history.append(choice)
            row_key = f"{history[-2]}|{history[-1]}"

    return txt, jsonl


# auxiliares
import math

def math_log_safe(x: float) -> float:
    # transforma prob em pseudo-log peso
    x = max(1e-12, float(x))
    return math.log(x)

def cycle_note(step_idx: int, cyc) -> str:
    # mapeia cada passo para label rítmico aproximado
    m = step_idx % len(cyc)
    d = cyc[m]
    if d in (3,): return "UNO"
    if d in (6,): return "DUO"
    if d in (9,): return "TRINITY"
    if d in (7,): return "SELAR"
    return "UNO"


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--P', required=True, help='P.json do FIT')
    ap.add_argument('--start', default='', help='Estado inicial simples ou par "A|B"')
    ap.add_argument('--steps', type=int, default=25)
    ap.add_argument('--actor', default='BLLUE', choices=['BLLUE','KODUX'])
    ap.add_argument('--temperature', type=float, default=1.0)
    ap.add_argument('--top_p', type=float, default=1.0)
    ap.add_argument('--cycle', default='3-6-9-7')
    ap.add_argument('--out', required=True, help='Caminho base de saída (TXT ou diretório)')
    ap.add_argument('--pi', default='', help='pi.json (opcional, melhora heurística de ator)')
    args = ap.parse_args()

    P_rows, P_cols, P, order = load_P(args.P)

    pi_rows, pi_vals = [], []
    if args.pi:
        pi_rows, pi_vals = load_pi(args.pi)
    else:
        # tenta P.json\npi.json no mesmo diretório
        p_path = pathlib.Path(args.P)
        guess_pi = p_path.with_name('pi.json')
        if guess_pi.exists():
            pi_rows, pi_vals = load_pi(str(guess_pi))

    txt, jsonl = sample_sequence(P_rows, P_cols, P, order, args.start, args.steps,
                                 args.actor, args.temperature, args.top_p, args.cycle,
                                 pi_rows, pi_vals)

    outp = pathlib.Path(args.out)
    if outp.suffix.lower() == '.txt':
        out_dir = outp.parent
        txt_path = outp
    else:
        out_dir = outp
        txt_path = out_dir/(f"SEQUENCIA_{args.actor}.txt")
    out_dir.mkdir(parents=True, exist_ok=True)

    jsonl_path = out_dir/(f"SEQUENCIA_{args.actor}.jsonl")

    with open(txt_path,'w',encoding='utf-8') as f:
        f.write('\n'.join(txt) + '\n')
    with open(jsonl_path,'w',encoding='utf-8') as f:
        for e in jsonl:
            f.write(json.dumps(e, ensure_ascii=False) + '\n')

    print("[SAMPLE] OK →", str(txt_path))