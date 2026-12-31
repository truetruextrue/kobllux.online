#!/usr/bin/env python3
import json, os, re, subprocess, sys, time

BASE = os.path.expanduser('~/workspace/your_files/livro_da_vida_2026-12-31')
SRC = os.path.join(BASE, 'LIVRO_DA_VIDA_COMPLETO.md')
AUD = os.path.join(BASE, 'audio')
os.makedirs(AUD, exist_ok=True)
lines = open(SRC, encoding='utf-8').read().splitlines()
SECTIONS = [
    ('01-hannah-abertura', 1, 58, 'avocado_v2:vdc_NOID59_pt_br'),
    ('02-kodux', 59, 134, 'avocado_v2:vdc_3756_pt_br_b85d2e43'),
    ('03-bllue', 135, 621, 'avocado_v2:vdc_21408_pt_br_dd34fe88'),
    ('04-kobllux', 622, 649, 'avocado_v2:vdc_5723_pt_br_2324b424'),
]

def clean(text):
    t = text
    t = re.sub(r'```\w*', ' ', t)
    t = t.replace('$$', ' ')
    t = re.sub(r'\\sum_\{n=1\}\^\{\\infty\}', ' somatório de n igual a 1 até infinito ', t)
    t = re.sub(r'\\text\{([^}]*)\}', r'\1', t)
    t = t.replace('\\times', ' vezes ').replace('\\div', ' dividido por ')
    t = t.replace('\\Delta', ' delta ').replace('\\infty', ' infinito ')
    t = t.replace('∞', ' infinito ').replace('∆', ' delta ').replace('Δ', ' delta ')
    t = t.replace('×', ' vezes ').replace('÷', ' dividido por ').replace('∴', ' portanto ')
    t = t.replace('→', ' para ').replace('·', ', ').replace('—', ', ').replace('–', ', ')
    t = re.sub(r'[*#`_>]', '', t)
    # remove emoji / pictographs / variation selectors, keep letters numbers punctuation
    t = re.sub(r'[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F\u200d]', ' ', t)
    t = re.sub(r'^\s*-\s+', '', t, flags=re.M)
    t = re.sub(r'[ \t]+', ' ', t)
    t = re.sub(r'\n{2,}', '\n', t)
    return t.strip()

def chunks(text, limit=700):
    paras = [p.strip() for p in text.split('\n') if p.strip()]
    out, cur = [], ''
    for p in paras:
        # split very long paragraph by sentences
        parts = [p] if len(p) <= limit else re.split(r'(?<=[.!?;:])\s+', p)
        for part in parts:
            if len(cur) + len(part) + 1 <= limit:
                cur = (cur + ' ' + part).strip()
            else:
                if cur: out.append(cur)
                while len(part) > limit:
                    cut = part.rfind(' ', 0, limit)
                    out.append(part[:cut]); part = part[cut+1:]
                cur = part
    if cur: out.append(cur)
    return out

inventory = []
for name, a, b, voice in SECTIONS:
    raw = '\n'.join(lines[a-1:b])
    cs = chunks(clean(raw))
    print(name, 'linhas', a, b, 'trechos', len(cs), 'chars', sum(len(c) for c in cs), flush=True)
    for i, c in enumerate(cs, 1):
        fn = f'{name}-{i:03d}.mp3'
        inventory.append({'secao': name, 'trecho': i, 'voz': voice, 'arquivo': fn, 'chars': len(c), 'texto': c})
json.dump(inventory, open(os.path.join(AUD, 'inventario_trechos.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('TOTAL trechos', len(inventory), flush=True)

fails = []
for idx, item in enumerate(inventory, 1):
    out = os.path.join(AUD, item['arquivo'])
    if os.path.exists(out) and os.path.getsize(out) > 1000:
        print(idx, item['arquivo'], 'ja existe, pulando', flush=True); continue
    ok = False
    for attempt in range(1, 4):
        r = subprocess.run(['/opt/hatch/bin/tts', 'speak', '--voice', item['voz'], '--language', 'pt',
                            '--output', out, '--text-stdin'],
                           input=item['texto'].encode('utf-8'), capture_output=True, timeout=300)
        # output may land in ~/workspace root
        alt = os.path.expanduser('~/workspace/' + item['arquivo'])
        if not (os.path.exists(out) and os.path.getsize(out) > 1000) and os.path.exists(alt):
            os.rename(alt, out)
        if os.path.exists(out) and os.path.getsize(out) > 1000:
            ok = True; break
        print(idx, item['arquivo'], 'tentativa', attempt, 'falhou rc', r.returncode,
              (r.stdout + r.stderr).decode('utf-8', 'ignore')[-300:], flush=True)
        time.sleep(20 * attempt)
    print(idx, '/', len(inventory), item['arquivo'], 'OK' if ok else 'FALHOU',
          os.path.getsize(out) if os.path.exists(out) else 0, flush=True)
    if not ok:
        fails.append(item['arquivo'])
        if len(fails) >= 3:
            print('PARANDO: 3 falhas acumuladas', fails, flush=True); sys.exit(2)
print('FIM falhas=', fails, flush=True)
