#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gera CODEX_FLUXO_BOOTLOADER.md a partir de dados/CODEX_TREE_AST.json + codex_flows.json.
Cada evidência é conferida contra a listagem tree -L2 (verificada = existe no caminho informado)."""
import json, sys, collections

ast_path, flows_path, out_path = sys.argv[1:4]
A = json.load(open(ast_path, encoding="utf-8"))
F = json.load(open(flows_path, encoding="utf-8"))

paths = {n["path"] for n in A["nodes"]}
tops = {t["name"] for t in A["tree"]}
def exists(p):
    return p in paths or p in tops or (p.startswith("apps/AI") and "apps" in tops)

total_ok = total = 0
for f in F["flows"]:
    f["ver"] = [(p, exists(p)) for p in f["evidencias"]]
    total += len(f["ver"]); total_ok += sum(1 for _, ok in f["ver"] if ok)
A["flows"] = F["flows"]
json.dump(A, open(ast_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

layers = collections.defaultdict(list)
for t in A["tree"]:
    layers[t["layer"]].append(t)
L = []
L += ["# CODEX — fluxo e coligações (Bootloader AST do TREE_CODEX.txt)", "",
      "> Fonte: listagem `ls` + `tree -L2` de `/storage/emulated/0/JESUS_VERBO/CODEX`. **Só há nomes** (2 níveis); o conteúdo das pastas não foi enviado. "
      "Tudo que está marcado como *inferido* vem dos nomes; o que está marcado como *provado* vem do código lido em `apps.7z`.", "",
      f"**Números:** {A['top_level']} entradas no topo · {A['entries']} entradas até o nível 2 · "
      + " · ".join(f"{k}: {len(v)}" for k, v in sorted(layers.items())), "",
      f"**Evidências conferidas:** {total_ok}/{total} caminhos citados nos fluxos existem na listagem.", ""]
L += ["## 1. Como o CODEX se organiza (3 camadas do próprio projeto)", "",
      "Classificação **heurística** por nome (regras em `ferramentas/apps_knowledge.json → codex_layers`): SEMENTE = axiomas, prompts, arquétipos, manifestos e índices conceituais; "
      "CORPO = código, motores, scripts e memória operacional; ESPÍRITO = manifestação (UI, voz, selos, episódios, saídas).", ""]
names = {"SEMENTE": "SEMENTE (meta-linguagem)", "CORPO": "CORPO (linguagem-ferramenta)", "ESPIRITO": "ESPÍRITO (manifestação)"}
for k in ("SEMENTE", "CORPO", "ESPIRITO"):
    L += [f"### {names[k]} — {len(layers[k])}", "", "| entrada | tipo | conteúdo visível (nível 2) |", "|---|---|---|"]
    for t in layers[k]:
        kids = ", ".join(c.split("/")[-1].replace("\n", " ") for c in t["children_depth2"][:6])
        more = f" … +{len(t['children_depth2']) - 6}" if len(t["children_depth2"]) > 6 else ""
        L.append(f"| `{t['name'].replace(chr(10), ' ')}` | {t['kind']} | {kids}{more} |")
    L.append("")
if layers.get("SEM_REGRA"):
    L += ["### Sem regra", "", ", ".join(f"`{t['name']}`" for t in layers["SEM_REGRA"]), ""]

L += ["## 2. Fluxos e coligações", ""]
for f in F["flows"]:
    ok = sum(1 for _, v in f["ver"] if v)
    L += [f"### {f['id']} · {f['nome']}", "", f"*Camada:* {f['camada']} · *evidências verificadas:* {ok}/{len(f['ver'])}", "", f["resumo"], "",
          "Evidências: " + " · ".join(f"`{p}`" + ("" if v else " ⚠️não encontrada") for p, v in f["ver"]), ""]

L += ["## 3. Diagrama do CODEX (inferido + provado)", "", "```mermaid", """flowchart LR
  subgraph SEM["SEMENTE"]
    S1["Prompts-núcleo e axiomas<br/>KOBLLUX_TRINITY_CORE_PROMPT.md<br/>VERDADE x INTEGRAR / DELTA_CORE"]
    S2["Arquétipos<br/>arquetipos/ ARCHETYPES/ KOBLLUX_BASE CFG"]
    S3["1_UNO / 02_PONTE / 03_MANIFESTO"]
  end
  subgraph COR["CORPO"]
    C1["SCRIPTS: kobllux_uno / dual / trinity<br/>roda_viva_3_6_9_7 / kblx_selar"]
    C2["Motores m1 a m4<br/>KOBLLUX_MIRROR + SCRIPTS"]
    C3["MYRMIDE / VEEB / FITLUX / INFODOSE_DUAL"]
    C4["Memoria: _index _rastro KOBLLUX_MEM Logs"]
    C5["apps/AI<br/>ChatGPT + KOBLLUX_DELTA7 + Gemini"]
  end
  subgraph ESP["ESPIRITO"]
    E1["HUB / web / MIRROR html"]
    E2["Voz: VOZ SSML CFG voices SIRI tts_router"]
    E3["Selos: SEALS SELOS tree.seal"]
    E4["Saidas: OUT outputs EP_BLLUE MOISES"]
  end
  EXT{{"Provedores de IA<br/>Groq OpenAI Gemini"}}
  S1 --> C1
  S2 --> C2
  S3 --> C3
  C1 --> C2
  C2 --> C4
  C3 --> C4
  C4 --> C5
  C5 <--> EXT
  C5 --> C4
  C4 --> E1
  C1 --> E3
  C5 --> E4
  E4 --> E2
  E3 --> S1""", "```", ""]

L += ["## 4. Bootloader — como usar", "",
      "O **bootloader AST** é `ferramentas/kobllux_bootloader_ast.py` (somente biblioteca padrão; roda no Termux). Sequência de boot:", "",
      "```bash",
      "# 0x03 DETECTAR  — conferir a listagem contra a pasta real (apps ou CODEX)",
      "python kobllux_bootloader_ast.py verify TREE_CODEX.txt /storage/emulated/0/JESUS_VERBO/CODEX/apps", "",
      "# 0x06 INTEGRAR  — AST da listagem + camadas (o que gerou CODEX_TREE_AST.json)",
      "python kobllux_bootloader_ast.py listing TREE_CODEX.txt --out saida --knowledge apps_knowledge.json", "",
      "# 0x09 EXPANDIR  — varredura completa com hashes + AST de cada .py + coligações + READMEs",
      "python kobllux_bootloader_ast.py scan /storage/emulated/0/JESUS_VERBO/CODEX --out saida_codex",
      "python kobllux_bootloader_ast.py scan /storage/emulated/0/JESUS_VERBO/CODEX/apps --out saida_apps --knowledge apps_knowledge.json",
      "python kobllux_bootloader_ast.py scan DIR --out saida --write-readmes-into DIR   # grava README_AST_ADENDO.md em cada pasta (modifica DIR)", "",
      "# 0x07 SELAR      — manifesto sha256 sai em saida/apps.sha256 (sha256sum -c apps.sha256)",
      "```", "",
      "**Limite honesto:** com apenas `TREE_CODEX.txt` o bootloader produz a AST *da árvore* (nomes, profundidade, camada, fluxos). A AST *de código* do CODEX inteiro exige rodar `scan` na pasta real (ou enviar o conteúdo); isso foi feito aqui só para `apps/`.", ""]
open(out_path, "w", encoding="utf-8").write("\n".join(L) + "\n")
print(f"evidências {total_ok}/{total}")
for f in F["flows"]:
    bad = [p for p, v in f["ver"] if not v]
    if bad: print(f["id"], "não encontradas:", bad)
