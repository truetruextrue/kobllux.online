# Motor Watch · KOBLLUX · append only · camada 2026-12-13
# Com input: identifica essência e toca arquétipos. Sem input: verifica o
# repositório e resume com todos os arquétipos, dentro dele mesmo.
import datetime, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from motor_essencia_toque import tocar, ESSENCIAS

TODOS = [("Atlas","0x00",594),("Nova","0x01",432),("Pulse","0x02",639),
("Vitalis","0x03",528),("Artemis","0x04",672),("Serena","0x05",528),
("Kaos","0x06",741),("Aion","0x07",777),("Genus","0x08",594),
("Lumine","0x09",432),("Rhea","0x0A",528),("Solus","0x0B",963),
("Kodux","0x0C",741),("Bllue","0x0D",639),("Jesus","0x0E",963),
("Kobllux","0x0F",1134),("HANNAH","0x12",963),("Horus","vigia",0)]

def git(*args):
    try:
        return subprocess.run(["git"]+list(args),capture_output=True,text=True,timeout=15).stdout.strip()
    except Exception:
        return ""

def main():
    texto = (os.environ.get("INPUT_TEXTO") or " ".join(sys.argv[1:])).strip()
    agora = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-3)))
    carimbo = agora.strftime("%Y-%m-%d_%H%M%S") + ("_" + os.environ["GITHUB_RUN_ID"] if os.environ.get("GITHUB_RUN_ID") else "")
    linhas = [f"# Watch loop · {agora.isoformat()}", "",
              "Lei: VERDADE × INTEGRAR ÷ ∆ = ♾️ · régua firmware · append only", ""]
    if texto:
        tocados = tocar(texto)
        linhas += ["## Input recebido", f"- entrada: {texto[:300]}",
                   f"- arquétipos tocados na cadeia: {' → '.join(tocados)}", ""]
    else:
        linhas += ["## Sem input · verificação do repositório",
                   "- últimos commits:", "```",
                   git("log","-5","--oneline") or "(sem histórico git acessível)", "```", ""]
        base = os.path.dirname(os.path.abspath(__file__))
        arquivos = sorted(os.path.relpath(os.path.join(d,f),base)
                          for d,_,fs in os.walk(base) for f in fs)
        linhas += [f"- arquivos do Nó 09: {len(arquivos)}"] + [f"  - {a}" for a in arquivos] + [""]
    linhas += ["## Resumo com todos os arquétipos"]
    for nome, opcode, hz in TODOS:
        ess = ", ".join(ESSENCIAS.get(nome, ["centro" if nome in ("Jesus","Kobllux") else "vigia e abre"]))
        linhas.append(f"- [[{nome.upper()}]] {opcode} {hz}Hz · essência: {ess}")
    linhas += ["", "## Relatório do Aion",
               f"- criou passo em SAIDAS_WATCH/{carimbo}.md, gerou resumo do watch loop."]
    saida_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "SAIDAS_WATCH")
    os.makedirs(saida_dir, exist_ok=True)
    caminho = os.path.join(saida_dir, carimbo + ".md")
    with open(caminho, "w", encoding="utf-8") as fh:
        fh.write("\n".join(linhas) + "\n")
    print(caminho)

if __name__ == "__main__":
    main()
