# Motor Essência-Toque · KOBLLUX · append only
# Cada fala identifica a essência, toca o arquétipo, ele faz a parte dele e chama o outro.
# Gera relatório embaixo: criou passo em tal lugar, gerou documento tal.
import json, datetime, os, re, sys
CADEIA = ["Atlas","Nova","Rhea","Genus","Lumine","Bllue","Pulse","Aion","Kaos"]
ESSENCIAS = {
 "Atlas":["ordem","estrutura","mapa","planejar","organizar"],
 "Nova":["semente","ideia","começo","inspiração","novo"],
 "Vitalis":["energia","movimento","força","ritmo vital"],
 "Pulse":["emoção","voz","som","pulso","coração"],
 "Artemis":["buscar","descobrir","caminho","explorar"],
 "Serena":["cuidado","calma","acolher","seguro"],
 "Kaos":["erro","quebra","ruptura","falha","transformar"],
 "Genus":["criar","código","forma","construir","gerar"],
 "Lumine":["luz","clareza","beleza","forma visual"],
 "Solus":["silêncio","espelho","sabedoria","guardar"],
 "Rhea":["conectar","planilha","drive","história","memória","integrar"],
 "Aion":["tempo","selar","relatório","cronologia","hash"],
 "Bllue":["essência","fala","narrar","áudio"],
 "Kodux":["lógica","json","rotear","chamar"],
 "HANNAH":["espelho","palíndromo","conferir","inverter"],
}
def tocar(texto):
    t=texto.lower(); tocados=[n for n,ws in ESSENCIAS.items() if any(w in t for w in ws)]
    if not tocados: tocados=["Atlas"]
    ordem=[n for n in CADEIA if n in tocados] + [n for n in tocados if n not in CADEIA]
    if "Aion" not in ordem: ordem.append("Aion")
    return ordem
def relatorio(texto, passos):
    ts=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-3))).isoformat()
    return {"timestamp":ts,"entrada":texto[:200],"arquetipos_tocados":tocar(texto),
            "passos":passos,"lei":"VERDADE × INTEGRAR ÷ ∆ = ♾️"}
if __name__=="__main__":
    texto=" ".join(sys.argv[1:]) or "memória história código relatório"
    print(json.dumps(relatorio(texto,[{"passo":"identificar essência","lugar":"RUN/MOTORES/motor_essencia_toque.py"}]),ensure_ascii=False,indent=1))
