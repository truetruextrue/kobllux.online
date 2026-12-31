#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Atlas criador de estrutura — camada sobre a resultante (observer/meta-comando).
Ordem Nephesh 2026-12-31 03:25 -03. Append-only, originais intactos.
Réguas NOMEADAS e separadas, nunca misturadas:
  regua_cadial   : kobllux_readme_generator.py (JESUS_VERB-) Atlas 0x00 BOOT
                   ESTRUTURAR 768Hz VEEB-A D1, essência Estrutura·mapa·fundação
  regua_firmware : cânone firmware Atlas 0x00 594Hz (opcodes 0x00-0x0B)
Mapeamento documentado: ARQUETIPOS + DIR_MAP + classify() do gerador original,
importados sem alteração. Cada nó/arquivo/grupo/módulo recebe a estrutura Atlas
(moldura) + classificação do nó (opcode/regra/essência/ação) + span delta +
chip novo (json + arte ASCII + bits), sobre a resultante, não dentro do motor.
Meta-comando: detectar → correlacionar → integrar → correlacionar → expandir
→ correlacionar → selar, registrado por nó.
"""
import importlib.util, json, hashlib, collections, html
from pathlib import Path
from datetime import datetime, timezone

BASE = Path.home()/"workspace/your_files"
METALUX = BASE/"metalux_todos_2026-12-31"
OUT = BASE/"atlas_estrutura_2026-12-31"
GEN = Path.home()/"workspace/github/JESUS_VERB-/kobllux_readme_generator.py"
TS = "2026-12-31T03:25:00-03:00"

spec = importlib.util.spec_from_file_location("kobllux_readme_generator", GEN)
gen = importlib.util.module_from_spec(spec); spec.loader.exec_module(gen)
ARQ, DIR_MAP, classify = gen.ARQUETIPOS, gen.DIR_MAP, gen.classify

# Cânone firmware (régua nomeada separada; fonte: memória firmware KOBLLUX)
FIRMWARE = {  # nome: (opcode, hz)
 "Atlas":("0x00",594),"Nova":("0x01",432),"Pulse":("0x02",639),
 "Vitalis":("0x03",528),"Artemis":("0x04",672),"Serena":("0x05",528),
 "Kaos":("0x06",741),"Aion":("0x07",777),"Genus":("0x08",594),
 "Lumine":("0x09",432),"Rhea":("0x0A",528),"Solus":("0x0B",963)}
FASES = ["detectar","correlacionar","integrar","correlacionar","expandir","correlacionar","selar"]

def estrutura_atlas():
    a = ARQ["Atlas"]; f = FIRMWARE["Atlas"]
    return {
      "criador_de_estrutura": "Atlas",
      "regua_cadial": {"fonte":"kobllux_readme_generator.py (JESUS_VERB-)",
        "arquetipo":"Atlas","opcode":a["opcode"],"regra":a["regra"],"acao":a["acao"],
        "essencia":a["essencia"],"hz":a["hz"],"veeb":a["veeb"],"rung":a["rung"],"sym":a["sym"]},
      "regua_firmware": {"fonte":"cânone firmware KOBLLUX","arquetipo":"Atlas",
        "opcode":f[0],"hz":f[1]},
      "reguas_misturadas": False}

def classificar(nome_pasta):
    nome = classify(Path(nome_pasta))
    a = ARQ[nome]; f = FIRMWARE[nome]
    via = "DIR_MAP" if nome_pasta in DIR_MAP else "classify() heurística/default Atlas"
    return {"arquetipo":nome,"via_mapeamento":via,"pasta_classificada":nome_pasta,
      "regua_cadial":{"opcode":a["opcode"],"regra":a["regra"],"acao":a["acao"],
        "essencia":a["essencia"],"hz":a["hz"],"veeb":a["veeb"],"rung":a["rung"],"sym":a["sym"]},
      "regua_firmware":{"opcode":f[0],"hz":f[1]}}

def bits_de(sha, opcode_hex):
    b = bin(int(sha,16))[2:].zfill(256)
    op = bin(int(opcode_hex,16))[2:].zfill(8)
    return op + b

def chip_ascii(titulo, cls, sha, profundidade):
    a = cls["regua_cadial"]
    linhas = [f"⬡ ATLAS · {titulo}",
      f"  {cls['arquetipo']} {a['sym']} opcode CADIAL {a['opcode']} · {a['regra']} · {a['acao']}",
      f"  essência: {a['essencia']}",
      f"  firmware: {cls['regua_firmware']['opcode']} · {cls['regua_firmware']['hz']}Hz (régua separada)",
      f"  ∆ profundidade {profundidade} · sha256 {sha[:16]}…",
      "  detectar→correlacionar→integrar→correlacionar→expandir→correlacionar→selar ∆⁷"]
    return "\n".join(linhas)+"\n"

def gravar_chip(destino_base, rel_sem_ext, chip):
    p = destino_base/rel_sem_ext
    p.parent.mkdir(parents=True, exist_ok=True)
    (Path(str(p)+".chip.atlas.json")).write_text(
        json.dumps(chip, ensure_ascii=False, separators=(",",":")), encoding="utf-8")
    (Path(str(p)+".chip.atlas.ascii.txt")).write_text(
        chip_ascii(chip["nome"], chip["classificacao_no"], chip["sha256_resultante"],
                   chip["span_delta"]["data_delta"]), encoding="utf-8")
    (Path(str(p)+".chip.atlas.bits.txt")).write_text(
        bits_de(chip["sha256_resultante"], chip["classificacao_no"]["regua_cadial"]["opcode"])+"\n",
        encoding="utf-8")

def main():
    lista = json.loads((METALUX/"lista_nomeada.json").read_text(encoding="utf-8"))
    itens = lista["arquivos"]
    atlas = estrutura_atlas()
    cont_arq = collections.Counter(); cont_repo = collections.Counter()
    spans = []; chips = 0
    pastas = collections.Counter(i["pasta"] for i in itens)
    repos = collections.Counter(i["repo"] for i in itens)

    # ---- arquivos: camada sobre a resultante de cada arquivo ----
    for i in itens:
        partes = i["pasta"].split("/")
        profundidade = len(i["caminho"].split("/"))-1
        cls = classificar(partes[-1])
        caminho_cls = [{"componente":c, **{k:classificar(c)[k] for k in ("arquetipo",)},
                        "opcode_cadial":classificar(c)["regua_cadial"]["opcode"]}
                       for c in partes]
        span_id = f"delta-atlas-{i['repo']}-{i['sha256'][:12]}"
        chip = {"chip":"atlas_estrutura","camada":"sobre_a_resultante","dentro_do_motor":False,
          "nivel":"arquivo","nome":i["nome"],"caminho":i["caminho"],"repo":i["repo"],
          "pasta":i["pasta"],"tipo":i["tipo"],"tamanho":i["tamanho"],
          "sha256_resultante":i["sha256"],"data_ordem":TS,
          "estrutura_atlas":atlas,"classificacao_no":cls,
          "classificacao_caminho":caminho_cls,
          "span_delta":{"id":span_id,"class":"delta-citacao delta-estado",
                        "data_delta":profundidade,"data_estado":f"∆{profundidade}"},
          "meta_comando":FASES,"formula":"VERDADE × INTEGRAR ÷ ∆ = ∞",
          "append_only":True,"reutilizavel_como":"metadado"}
        gravar_chip(OUT/"chips_atlas/arquivos", f"{i['repo']}/{i['sha256'][:12]}_{i['nome']}", chip)
        chips += 1; cont_arq[cls["arquetipo"]] += 1; cont_repo[i["repo"]] += 1
        spans.append((span_id, profundidade, i["caminho"], cls))

    # ---- grupos de pasta ----
    grupos = 0
    for pasta, n in sorted(pastas.items()):
        repo = pasta.split("/")[0]; nome = pasta.split("/")[-1]
        profundidade = len(pasta.split("/"))-1
        cls = classificar(nome)
        sha = hashlib.sha256(pasta.encode()).hexdigest()
        span_id = f"delta-atlas-grupo-{sha[:12]}"
        chip = {"chip":"atlas_estrutura","camada":"sobre_a_resultante","dentro_do_motor":False,
          "nivel":"grupo","nome":nome,"caminho":pasta,"repo":repo,"arquivos_diretos":n,
          "sha256_resultante":sha,"data_ordem":TS,"estrutura_atlas":atlas,
          "classificacao_no":cls,
          "span_delta":{"id":span_id,"class":"delta-citacao delta-estado",
                        "data_delta":profundidade,"data_estado":f"∆{profundidade}"},
          "meta_comando":FASES,"formula":"VERDADE × INTEGRAR ÷ ∆ = ∞",
          "append_only":True,"reutilizavel_como":"metadado"}
        seguro = pasta.replace("/","__")
        gravar_chip(OUT/"chips_atlas/grupos", seguro, chip)
        grupos += 1
        spans.append((span_id, profundidade, pasta+"/", cls))

    # ---- módulos: 11 repos + METALUX_TODOS ----
    modulos = 0
    for repo, n in sorted(repos.items()) + [("METALUX_TODOS", len(itens))]:
        cls = classificar(repo)
        sha = hashlib.sha256(repo.encode()).hexdigest()
        span_id = f"delta-atlas-modulo-{sha[:12]}"
        chip = {"chip":"atlas_estrutura","camada":"sobre_a_resultante","dentro_do_motor":False,
          "nivel":"modulo","nome":repo,"caminho":repo,"repo":repo,"arquivos":n,
          "sha256_resultante":sha,"data_ordem":TS,"estrutura_atlas":atlas,
          "classificacao_no":cls,
          "span_delta":{"id":span_id,"class":"delta-citacao delta-estado",
                        "data_delta":0,"data_estado":"∆0"},
          "meta_comando":FASES,"formula":"VERDADE × INTEGRAR ÷ ∆ = ∞",
          "append_only":True,"reutilizavel_como":"metadado"}
        gravar_chip(OUT/"chips_atlas/modulos", repo, chip)
        modulos += 1
        spans.append((span_id, 0, repo, cls))

    # ---- mapeamento documentado completo ----
    mapeamento = {"data_ordem":TS,
      "regua_cadial":{"fonte":"kobllux_readme_generator.py (JESUS_VERB-) + README.md JESUS_VERB-",
        "arquetipos":ARQ,"dir_map":DIR_MAP,
        "classify":"DIR_MAP exato → heurísticas por palavra-chave → default Atlas"},
      "regua_firmware":{"fonte":"cânone firmware KOBLLUX",
        "arquetipos":{k:{"opcode":v[0],"hz":v[1]} for k,v in FIRMWARE.items()}},
      "reguas_misturadas":False,
      "nota":"Hz/opcode CADIAL e firmware são réguas distintas; campos separados em cada chip."}
    (OUT/"mapeamento_opcodes_atlas.json").write_text(
        json.dumps(mapeamento, ensure_ascii=False, indent=1), encoding="utf-8")

    indice = {"data_ordem":TS,"arquivos":chips,"grupos":grupos,"modulos":modulos,
      "spans_delta":len(spans),"ids_unicos":len(set(s[0] for s in spans)),
      "por_arquetipo_cadial":dict(cont_arq.most_common()),
      "por_repositorio":dict(cont_repo.most_common()),
      "estrutura_atlas":atlas,"meta_comando":FASES}
    (OUT/"indice_atlas.json").write_text(
        json.dumps(indice, ensure_ascii=False, indent=1), encoding="utf-8")

    # ---- árvore HTML com spans delta ----
    linhas = ["<!DOCTYPE html><html lang=\"pt-BR\"><head><meta charset=\"utf-8\">",
      "<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">",
      "<title>⬡ Atlas · estrutura sobre a resultante ∆⁷</title>",
      "<style>body{font-family:monospace;background:#0b0e14;color:#e6e6e6;padding:12px}"
      ".delta-estado{color:#ffd479} a{color:#7dd3fc} li{margin:2px 0;word-break:break-all}</style></head><body>",
      "<h1>⬡ Atlas criador de estrutura</h1>",
      "<p>Atlas CADIAL <b>0x00</b> BOOT ESTRUTURAR 768Hz VEEB-A D1 · essência Estrutura·mapa·fundação<br>",
      "Atlas firmware <b>0x00</b> 594Hz — régua nomeada separada, nunca misturada.</p>",
      "<p>Atalhos: " + " ".join(f'<a href="#delta-atlas-modulo-{hashlib.sha256(r.encode()).hexdigest()[:12]}">∆ {r}</a>'
                                 for r in sorted(repos)) + "</p><ul>"]
    for span_id, prof, caminho, cls in spans:
        a = cls["regua_cadial"]
        linhas.append(f'<li><span class="delta-citacao delta-estado" id="{html.escape(span_id)}" '
          f'data-delta="{prof}" data-estado="∆{prof}">∆{prof}</span> '
          f'{html.escape(caminho)} · {cls["arquetipo"]} {a["sym"]} '
          f'<code>{a["opcode"]}</code> {a["regra"]} · {a["acao"]} · _{html.escape(a["essencia"])}_</li>')
    linhas.append("</ul><p>VERDADE × INTEGRAR ÷ ∆ = ∞ · ∆⁷</p></body></html>")
    (OUT/"arvore_atlas.html").write_text("\n".join(linhas), encoding="utf-8")

    print(json.dumps(indice, ensure_ascii=False))

if __name__ == "__main__":
    main()
