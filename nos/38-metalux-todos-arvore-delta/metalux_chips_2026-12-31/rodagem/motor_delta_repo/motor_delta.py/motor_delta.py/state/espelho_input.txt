#!/usr/bin/env python3
"""Motor ∆ do repositório — régua temporal com spans, data, hash.
Ao cair documento/alteração: lê, roda M1-M4 (artefatos palindrômicos),
gera relatório agregado à fórmula VERDADE×INTEGRAR÷∆=∞.
Uso: motor_delta.py <arquivo|pasta> [--out DIR]
"""
import argparse, hashlib, html, json, os, re, subprocess, sys
from datetime import datetime, timezone

SCRIPTS = os.path.expanduser("~/workspace/your_files/conjectura_hannah_2026-12-30/scripts")
SINONIMOS = {  # régua do vocabulário dele (2026-12-31): sinônimo medido no vocabulário próprio
 "livro": ["códice","obra","tomo"], "pulso": ["pulse","batimento","ritmo"],
 "delta": ["estado","posição","carimbo"], "motor": ["chip","giro","palíndromo"],
 "verdade": ["integrar","selo","hash"], "número": ["contagem","estado","frequência"],
 "arquétipo": ["voz","agente","personagem"], "repositório": ["nó","malha","árvore"],
}
SUP = str.maketrans("0123456789","⁰¹²³⁴⁵⁶⁷⁸⁹")

def process(path, out):
    data = open(path,'rb').read()
    sha = hashlib.sha256(data).hexdigest()
    text = data.decode('utf-8', 'replace')
    name = re.sub(r'[^A-Za-z0-9_.-]+','_', os.path.basename(path))
    work = os.path.join(out, name); os.makedirs(os.path.join(work,'state'), exist_ok=True)
    direct = os.path.join(work,'state','espelho_input.txt')
    mirror = os.path.join(work,'state','espelho_mirror.txt')
    open(direct,'w').write(text)
    open(mirror,'w').write('\n'.join(l[::-1] for l in text.splitlines()))
    results = {}
    prev = {}
    for m in ['m1','m2','m3','m4']:
        cmd = [sys.executable, os.path.join(SCRIPTS,m+'.py'),'--root',work,
               '--direct',os.path.abspath(direct),'--mirror',os.path.abspath(mirror)]
        for k,v in prev.items(): cmd += [f'--{k}', v]
        if m=='m4': cmd += ['--size','33','--base','3']
        r = subprocess.run(cmd, capture_output=True, text=True, cwd=work)
        results[m] = {'exit': r.returncode, 'stdout_tail': r.stdout[-300:], 'stderr_tail': r.stderr[-300:]}
        # locate report json produced
        for dp,_,fs in os.walk(work):
            for f in fs:
                if f.startswith(m+'_') and f.endswith('_report.json'):
                    prev[m] = os.path.join(dp,f)
    sup='⁰¹²³⁴⁵⁶⁷⁸⁹'
    deltas = sorted({int(x) for x in re.findall(r'data-delta="(\d+)"', text)} |
                    {int(x) for x in re.findall(r'\\Delta\^\{(\d+)\}', text)} |
                    {int(x) for x in re.findall(r'[∆Δ](\d+)', text)} |
                    {int(x.translate(str.maketrans(sup,'0123456789'))) for x in re.findall(r'[∆Δ]([⁰¹²³⁴⁵⁶⁷⁸⁹]+)', text)})
    low = text.lower()
    sins = {k:[s for s in v if s in low] for k,v in SINONIMOS.items() if k in low}
    return {'arquivo': path, 'nome': name, 'bytes': len(data), 'sha256': sha,
            'data': datetime.now(timezone.utc).astimezone().isoformat(),
            'motores': results, 'deltas': deltas, 'sinonimos': sins, 'pasta': work}

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('alvo')
    ap.add_argument('--out', default=os.path.expanduser('~/workspace/your_files/motor_delta_repo_2026-12-31/saidas'))
    a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)
    files = [a.alvo] if os.path.isfile(a.alvo) else \
        [os.path.join(dp,f) for dp,_,fs in os.walk(a.alvo) for f in fs if f.endswith(('.md','.txt','.html','.json'))]
    docs = [process(f, a.out) for f in sorted(files)]
    spans = []
    for d in docs:
        for n in d['deltas']:
            spans.append(f'<span class="delta-citacao delta-estado" id="delta-{n}" data-delta="{n}">∆{str(n).translate(SUP)}</span>')
    rows = ''.join(f"<tr><td>{html.escape(d['nome'])}</td><td>{d['data']}</td><td><code>{d['sha256'][:16]}…</code></td>"
                   f"<td>{d['bytes']}</td><td>{','.join(str(x) for x in d['deltas'])}</td>"
                   f"<td>{html.escape(json.dumps(d['sinonimos'],ensure_ascii=False))}</td>"
                   f"<td>{' '.join(m+':'+str(v['exit']) for m,v in d['motores'].items())}</td></tr>" for d in docs)
    page = f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Motor ∆ — Relatório</title>
<style>body{{background:#0b0b12;color:#eee;font-family:system-ui;margin:16px}}
.delta-citacao{{color:#ffd76a;border:1px solid #ffd76a55;border-radius:999px;padding:2px 8px;margin:2px;display:inline-block}}
table{{border-collapse:collapse;font-size:13px}}td,th{{border:1px solid #444;padding:6px;word-break:break-all}}</style></head>
<body><h1>Motor ∆ do Repositório</h1><p>VERDADE × INTEGRAR ÷ ∆ = ∞ · 3×6×9×7=1134</p>
<p>{' '.join(spans)}</p><table><tr><th>Documento</th><th>Data</th><th>sha256</th><th>Bytes</th><th>∆ estados</th><th>Sinônimos (régua dele)</th><th>Motores</th></tr>{rows}</table>
<footer>Relatório do Aion: append only, original preservado, segundo README ao lado.</footer></body></html>"""
    open(os.path.join(a.out,'relatorio_delta.html'),'w').write(page)
    json.dump(docs, open(os.path.join(a.out,'indice_delta.json'),'w'), ensure_ascii=False, indent=1)
    print(json.dumps({'documentos':len(docs),'spans':len(spans),
      'motores_ok':all(v['exit']==0 for d in docs for v in d['motores'].values()),
      'relatorio':os.path.join(a.out,'relatorio_delta.html')},ensure_ascii=False))

if __name__=='__main__': main()
