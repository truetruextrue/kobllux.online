# Watch por ramo do DNA · camada append-only 2026-12-13
# Resume também por ramo espaço/tempo/espírito, dentro dele mesmo.
import os, sys, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from motor_dna import ativar, RAMOS
def resumo_ramo(texto=""):
    a=ativar(texto or "verificação sem input memória tempo verdade")
    linhas=["## Resumo por ramo do DNA",
      f"- raiz: {a['dna']['raiz']}", f"- ramo dominante: {a['dna']['ramo']}",
      f"- dimensão: {a['dna']['dimensao']}"]
    for ramo in RAMOS:
        arqs=[k for k,v in a['dna']['ramos_por_arquetipo'].items() if v==ramo]
        linhas.append(f"- ramo {ramo}: {', '.join(arqs) or 'silencioso neste toque'}")
    return "\n".join(linhas)
if __name__=="__main__":
    print(resumo_ramo(" ".join(sys.argv[1:])))
