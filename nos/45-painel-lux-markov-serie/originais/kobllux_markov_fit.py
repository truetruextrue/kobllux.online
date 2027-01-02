#!//bin/env python3
# coding: utf-8
"""
KOBLLUX · Markov FIT (UNO→DUO→TRINITY)

- Lê LOG.jsonl (append-only) com eventos {ts, actor, state, action, note}
- Estima matriz de transição P (ordem 1 ou 2 com superestado "A|B")
- Suavização de Laplace (alpha)
- Viés palindrômico: mistura P[i,j] com P[i',j'] (mirror-bias)
- Peso rítmico por note: UNO/DUO/TRINITY/SELAR (w-uno, w-duo, w-trinity, w-selar)
- π por power-iteration (+ marginal por estado simples quando ordem=2)
- Entropias por linha e média
- Selo ∆7 (sha256 de P.json + pi.json + manifest.meta.json)
"""
import argparse, json, pathlib, math, hashlib, time
from collections import defaultdict, Counter

DEF_STATES = [
    "NOVA","ATLAS","VITALIS","PULSE","ARTEMIS","SERENA",
    "KAOS","GENUS","LUMINE","RHEA","SOLUS","AION"
]

STAGE_WEIGHTS = {
    "UNO": 1.0, "DUO": 1.1, "TRINITY": 1.05, "SELAR": 1.15
}

def read_jsonl(path):
    out = []
    with open(path, 'r', encoding='utf-8') as f:
        for line in f:
            line=line.strip()
            if not line: continue
            try:
                out.append(json.loads(line))
            except Exception:
                pass
    # ordena por timestamp se disponível
    out.sort(key=lambda e: e.get('ts',''))
    return out

def load_states(path):
    if not path: return DEF_STATES
    with open(path,'r',encoding='utf-8') as f:
        data = json.load(f)
        if isinstance(data, dict) and 'states' in data:
            return data['states']
        if isinstance(data, list): return data
    return DEF_STATES

def load_mirror(path):
    if not path: return {}
    with open(path,'r',encoding='utf-8') as f:
        return json.load(f)

def seal_sha256_text(s: str) -> str:
    return hashlib.sha256(s.encode('utf-8')).hexdigest()

def _coerce_square(P):
    """Converte lista de listas/dicts em matriz NxN float."""
    n = len(P)
    Q = [[0.0]*n for _ in range(n)]
    for i, row in enumerate(P):
        if isinstance(row, dict):
            for j, p in row.items():
                if 0 <= j < n:
                    Q[i][j] = float(p)
        else:
            # Trunca/zera fora do range para garantir NxN
            for j, p in enumerate(row[:n]):
                Q[i][j] = float(p)
    return Q

def _row_stochastic(Q):
    """Normaliza linhas; se soma=0, cria auto-loop."""
    for i, row in enumerate(Q):
        s = sum(row)
        if s > 0:
            inv = 1.0/s
            for j in range(len(row)): row[j] *= inv
        else:
            # linha morta → self-loop
            Q[i][i] = 1.0
    return Q

def power_iteration(P, iters=500, tol=1e-12):
    """Vetor estacionário de P (linha-estocástica)."""
    Q = _row_stochastic(_coerce_square(P))
    n = len(Q)
    # começa uniforme
    pi = [1.0/n]*n
    for _ in range(iters):
        nxt = [0.0]*n
        # pi_new = pi @ Q
        for i in range(n):
            pii = pi[i]
            row = Q[i]
            for j, p in enumerate(row):
                if p: nxt[j] += pii*p
        # normaliza e checa convergência
        s = sum(nxt)
        if s == 0:
            nxt = [1.0/n]*n
        else:
            inv = 1.0/s
            nxt = [x*inv for x in nxt]
        err = sum(abs(a-b) for a, b in zip(pi, nxt))
        pi = nxt
        if err < tol:
            break
    return pi
def row_entropy(row):
    eps=1e-12
    return -sum(p*math.log(p+eps,2) for p in row if p>0)

def fit(events, states, order, alpha, mirror_map, mirror_bias, stage_weights):
    # extrai sequência de estados simples
    seq = [e.get('state') for e in events if e.get('state') in states]
    notes= [e.get('note','') for e in events if e.get('state') in states]
    if len(seq) < 2:
        raise SystemExit("[fit] Poucos eventos com 'state' válido — adicione mais ao LOG.jsonl")

    if order == 1:
        rows = states[:]  # i
        cols = states[:]  # j
        C = defaultdict(lambda: Counter())
        for (s_prev, s_curr, note) in zip(seq[:-1], seq[1:], notes[1:]):
            w = stage_weights.get(note.upper(), 1.0)
            C[s_prev][s_curr] += w
    else:
        # superestado = "A|B"  (t-1, t) → t+1
        rows = []
        C = defaultdict(lambda: Counter())
        cols = states[:]
        for i in range(1, len(seq)-1):
            A = seq[i-1]; B = seq[i]
            pair = f"{A}|{B}"
            if pair not in rows: rows.append(pair)
            note = notes[i]
            w = stage_weights.get(note.upper(), 1.0)
            C[pair][seq[i+1]] += w

    # monta P com Laplace alpha
    S_rows = rows
    S_cols = cols
    idx_row = {s:i for i,s in enumerate(S_rows)}
    idx_col = {s:j for j,s in enumerate(S_cols)}

    P = [[0.0 for _ in S_cols] for __ in S_rows]
    for i, src in enumerate(S_rows):
        total = sum(C[src].values())
        for j, dst in enumerate(S_cols):
            num = C[src][dst] + alpha
            den = total + alpha*len(S_cols)
            P[i][j] = num/den if den>0 else 1.0/len(S_cols)

    # aplica viés palindrômico (espelhos)
    if mirror_map and mirror_bias>0:
        lam = mirror_bias
        # para cada i,j mistura com i',j'
        for i, src in enumerate(S_rows):
            if '|' in src and order==2:
                a,b = src.split('|',1)
                a_m = mirror_map.get(a, a)
                b_m = mirror_map.get(b, b)
                src_m = f"{a_m}|{b_m}"
            else:
                src_m = mirror_map.get(src, src)
            if src_m not in idx_row: # se não existir, pula
                continue
            im = idx_row[src_m]
            for j, dst in enumerate(S_cols):
                dst_m = mirror_map.get(dst, dst)
                if dst_m not in idx_col: continue
                jm = idx_col[dst_m]
                P[i][j] = (1.0-lam)*P[i][j] + lam*P[im][jm]
        # renormaliza cada linha
        for i in range(len(P)):
            s = sum(P[i])
            if s>0: P[i] = [x/s for x in P[i]]

    # π: sobre linhas (ordem1: estados; ordem2: superestados)
   pi = power_iteration(P)

    meta = {
        "order": order,
        "alpha": alpha,
        "mirror_bias": mirror_bias,
        "stage_weights": stage_weights,
        "rows": S_rows,
        "cols": S_cols,
        "created": time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
        "law": "VERDADE×INTEGRAR÷∆=♾️"
    }

    # entropias
    entropies = {S_rows[i]: row_entropy(P[i]) for i in range(len(S_rows))}
    meta["row_entropies_bits"] = entropies
    meta["avg_row_entropy_bits"] = sum(entropies.values())/max(1,len(entropies))

    # marginal π simples quando ordem=2 (probabilidade de estar em cada estado simples)
    if order == 2:
        # aproximação: π_s(s) = sum_{row startswith *|s or s|*} π_row * P[row, s_next]? Simples: frequência de s como segunda posição dos rows, ponderada por π_row
        # aqui: projeta π de superestados para estados simples pegando a 2ª posição do par
        simple_states = {s:0.0 for s in states}
        for row, pr in zip(S_rows, pi):
            if '|' in row:
                a,b = row.split('|',1)
                if b in simple_states:
                    simple_states[b] += pr
        meta["pi_simple"] = simple_states

    return P, pi, meta

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--events', required=True, help='LOG.jsonl com eventos')
    ap.add_argument('--states', default='', help='JSON com lista de estados (12 arquétipos)')
    ap.add_argument('--order', type=int, default=2, choices=[1,2])
    ap.add_argument('--alpha', type=float, default=1.0)
    ap.add_argument('--pal-mirror', default='')
    ap.add_argument('--mirror-bias', type=float, default=0.1)
    ap.add_argument('--w-uno', type=float, default=STAGE_WEIGHTS['UNO'])
    ap.add_argument('--w-duo', type=float, default=STAGE_WEIGHTS['DUO'])
    ap.add_argument('--w-trinity', type=float, default=STAGE_WEIGHTS['TRINITY'])
    ap.add_argument('--w-selar', type=float, default=STAGE_WEIGHTS['SELAR'])
    ap.add_argument('--out', required=True, help='Caminho destino do P.json (ou diretório)')
    args = ap.parse_args()

    events = read_jsonl(args.events)
    states = load_states(args.states)
    mirror = load_mirror(args.pal_mirror)
    stage_w = {
        'UNO': args.w_uno,
        'DUO': args.w_duo,
        'TRINITY': args.w_trinity,
        'SELAR': args.w_selar,
    }

    P, pi, meta = fit(events, states, args.order, args.alpha, mirror, args.mirror_bias, stage_w)

    outp = pathlib.Path(args.out)
    if outp.suffix.lower() == '.json':
        out_dir = outp.parent
        P_path = outp
    else:
        out_dir = outp
        P_path = out_dir/"P.json"
    out_dir.mkdir(parents=True, exist_ok=True)
    pi_path = out_dir/"pi.json"
    meta_path = out_dir/"manifest.meta.json"

    with open(P_path,'w',encoding='utf-8') as f:
        json.dump({"rows": meta['rows'], "cols": meta['cols'], "P": P, "order": meta['order']}, f, ensure_ascii=False, indent=2)
    with open(pi_path,'w',encoding='utf-8') as f:
        json.dump({"rows": meta['rows'], "pi": pi}, f, ensure_ascii=False, indent=2)
    with open(meta_path,'w',encoding='utf-8') as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)

    # selo ∆7
    P_txt = pathlib.Path(P_path).read_text(encoding='utf-8')
    pi_txt = pathlib.Path(pi_path).read_text(encoding='utf-8')
    meta_txt = pathlib.Path(meta_path).read_text(encoding='utf-8')
    blob = P_txt + "\n" + pi_txt + "\n" + meta_txt
    seal = {
        "algo": "sha256",
        "created": time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
        "delta7": seal_sha256_text(blob)
    }
    with open(out_dir/"manifest.seal.json", 'w', encoding='utf-8') as f:
        json.dump(seal, f, ensure_ascii=False, indent=2)
    print("[FIT] OK →", str(P_path))