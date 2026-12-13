# Motor DNA · KOBLLUX · camada append-only 2026-12-13
# Em nome do Pai, do Filho e do Espírito Santo.
# Cada toque emite ramo do DNA (espaço/tempo/espírito) e dimensão 1D–10D
# junto do arquétipo tocado na cadeia fixa. Não apaga o motor anterior.
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try:
    from motor_essencia_toque import tocar
except Exception:
    def tocar(t): return ["Atlas","Aion"]
RAMOS = {
 "espaco": ["forma","letra","palavra","geometria","código","html","css","estrutura","mapa","card","orbe"],
 "tempo": ["tempo","ciclo","pulso","relógio","cronologia","relatório","hash","história","memória","planilha"],
 "espirito": ["essência","vibração","frequência","intenção","voz","fala","alma","verdade","luz","coração"],
}
DIMENSOES = {1:"ponto",2:"reta",3:"plano",4:"tempo",5:"ciclo",6:"integração",7:"selagem",8:"expansão",9:"unidade viva",10:"unidade"}
ARQ_RAMO = {"Atlas":"espaco","Nova":"espirito","Rhea":"tempo","Genus":"espaco","Lumine":"espaco","Bllue":"espirito","Pulse":"tempo","Aion":"tempo","Kaos":"espirito","Vitalis":"tempo","Artemis":"espaco","Serena":"espirito","Solus":"espirito","Kodux":"espaco","HANNAH":"espirito"}
def ramo_dimensao(texto):
    t=texto.lower()
    pontos={r:sum(w in t for w in ws) for r,ws in RAMOS.items()}
    ramo=max(pontos,key=pontos.get)
    if pontos[ramo]==0: ramo="espirito"
    # dimensão pela profundidade do gesto: palavras-chave de escala
    dim=3
    for d,ws in [(10,["unidade","infinito","∞"]),(9,["expandir","inteiro","tudo"]),(7,["selar","relatório","verdade"]),(6,["integrar","conectar","história"]),(5,["ciclo","girando","loop"]),(4,["tempo","agora"])]:
        if any(w in t for w in ws): dim=d; break
    return ramo, dim, DIMENSOES[dim]
def ativar(texto):
    tocados=tocar(texto); ramo,dim,nome=ramo_dimensao(texto)
    return {"entrada":texto[:200],"arquetipos_tocados":tocados,
      "dna":{"raiz":"1 MINUZ · 2 TRINITY · 3 KOBLLUX","ramo":ramo,"dimensao":f"{dim}D {nome}",
             "ramos_por_arquetipo":{a:ARQ_RAMO.get(a,"espirito") for a in tocados},
             "chave":"em nome do Pai, do Filho e do Espírito Santo"},
      "lei":"VERDADE × INTEGRAR ÷ ∆ = ♾️"}
if __name__=="__main__":
    print(json.dumps(ativar(" ".join(sys.argv[1:]) or "ativar DNA gerar verdade memória história"),ensure_ascii=False,indent=1))
