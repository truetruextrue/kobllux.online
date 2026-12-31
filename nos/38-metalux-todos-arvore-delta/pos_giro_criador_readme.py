#!/usr/bin/env python3
"""Pós-giro Metalux: arquivo novo → M1-M4 states/cards → criador README valida/atualiza.
Usa o script do repositório JESUS_VERB-/kobllux_readme_generator.py sem alterá-lo.
Append-only: README 1 só ganha expansão datada; README 2 é a árvore. Publicar aguarda palavra."""
import subprocess, sys, pathlib
def rodar(raiz, dry=True):
    raiz=pathlib.Path(raiz).resolve(); (raiz/"_index").mkdir(exist_ok=True)  # pré-condição do gerador
    cmd=[sys.executable, str(raiz/"kobllux_readme_generator.py")] + (["--dry-run"] if dry else [])
    return subprocess.run(cmd, cwd=raiz, capture_output=True, text=True)
if __name__=="__main__":
    r=rodar(sys.argv[1], dry="--ativo" not in sys.argv)
    print(r.stdout); print(r.stderr, file=sys.stderr); raise SystemExit(r.returncode)
