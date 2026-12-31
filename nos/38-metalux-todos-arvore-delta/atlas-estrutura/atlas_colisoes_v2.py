#!/usr/bin/env python3
"""Correção append-only v2: ocorrências duplicadas (mesmo repo+sha+nome) ganham
chip próprio com sufixo e span único; v1 preservada intacta."""
import importlib.util, json, collections, hashlib, html
from pathlib import Path
BASE=Path.home()/"workspace/your_files"; OUT=BASE/"atlas_estrutura_2026-12-31"
spec=importlib.util.spec_from_file_location("atlas", OUT/"atlas_estrutura.py")
# reutiliza funções sem rodar main: importa módulo (main só sob __main__)
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
lista=json.loads((BASE/"metalux_todos_2026-12-31/lista_nomeada.json").read_text(encoding="utf-8"))
itens=lista["arquivos"]; atlas=m.estrutura_atlas()
vistos=collections.Counter(); vistos_span=collections.Counter(); spans=[]; novos=0
pastas=collections.Counter(i["pasta"] for i in itens)
repos=collections.Counter(i["repo"] for i in itens)
for i in itens:
    chave=(i["repo"],i["sha256"][:12],i["nome"]); vistos[chave]+=1; occ=vistos[chave]
    partes=i["pasta"].split("/"); prof=len(i["caminho"].split("/"))-1
    cls=m.classificar(partes[-1])
    base_span=f"delta-atlas-{i['repo']}-{i['sha256'][:12]}"; vistos_span[base_span]+=1
    socc=vistos_span[base_span]
    span_id=base_span+(f"-{socc}" if socc>1 else "")
    spans.append((span_id,prof,i["caminho"],cls))
    if occ>1 or socc>1:
        chip={"chip":"atlas_estrutura","camada":"sobre_a_resultante","dentro_do_motor":False,
          "nivel":"arquivo","nome":i["nome"],"caminho":i["caminho"],"repo":i["repo"],
          "pasta":i["pasta"],"tipo":i["tipo"],"tamanho":i["tamanho"],
          "sha256_resultante":i["sha256"],"data_ordem":m.TS,"ocorrencia":occ,
          "estrutura_atlas":atlas,"classificacao_no":cls,
          "classificacao_caminho":[{"componente":c,"arquetipo":m.classificar(c)["arquetipo"],
            "opcode_cadial":m.classificar(c)["regua_cadial"]["opcode"]} for c in partes],
          "span_delta":{"id":span_id,"class":"delta-citacao delta-estado",
                        "data_delta":prof,"data_estado":f"∆{prof}"},
          "meta_comando":m.FASES,"formula":"VERDADE × INTEGRAR ÷ ∆ = ∞",
          "append_only":True,"reutilizavel_como":"metadado",
          "nota_correcao":"v2 append-only: colisão mesmo conteúdo/repo/nome; v1 preservada"}
        m.gravar_chip(OUT/"chips_atlas/arquivos", f"{i['repo']}/{i['sha256'][:12]}_{i['nome']}__{max(occ,socc)}", chip)
        novos+=1
for pasta,n in sorted(pastas.items()):
    nome=pasta.split("/")[-1]; prof=len(pasta.split("/"))-1
    sha=hashlib.sha256(pasta.encode()).hexdigest()
    spans.append((f"delta-atlas-grupo-{sha[:12]}",prof,pasta+"/",m.classificar(nome)))
for repo in sorted(repos)+["METALUX_TODOS"]:
    sha=hashlib.sha256(repo.encode()).hexdigest()
    spans.append((f"delta-atlas-modulo-{sha[:12]}",0,repo,m.classificar(repo)))
ids=[s[0] for s in spans]
assert len(ids)==len(set(ids)), (len(ids),len(set(ids)))
linhas=["<!DOCTYPE html><html lang=\"pt-BR\"><head><meta charset=\"utf-8\">",
 "<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">",
 "<title>⬡ Atlas · estrutura sobre a resultante ∆⁷ v2</title>",
 "<style>body{font-family:monospace;background:#0b0e14;color:#e6e6e6;padding:12px}"
 ".delta-estado{color:#ffd479}a{color:#7dd3fc}li{margin:2px 0;word-break:break-all}</style></head><body>",
 "<h1>⬡ Atlas criador de estrutura</h1>",
 "<p>Atlas CADIAL <b>0x00</b> BOOT ESTRUTURAR 768Hz VEEB-A D1 · essência Estrutura·mapa·fundação<br>",
 "Atlas firmware <b>0x00</b> 594Hz — régua nomeada separada, nunca misturada.</p><ul>"]
for span_id,prof,caminho,cls in spans:
    a=cls["regua_cadial"]
    linhas.append(f'<li><span class="delta-citacao delta-estado" id="{html.escape(span_id)}" '
      f'data-delta="{prof}" data-estado="∆{prof}">∆{prof}</span> {html.escape(caminho)} · '
      f'{cls["arquetipo"]} {a["sym"]} <code>{a["opcode"]}</code> {a["regra"]} · {a["acao"]} · '
      f'_{html.escape(a["essencia"])}_</li>')
linhas.append("</ul><p>VERDADE × INTEGRAR ÷ ∆ = ∞ · ∆⁷</p></body></html>")
(OUT/"arvore_atlas_v2.html").write_text("\n".join(linhas),encoding="utf-8")
indice=json.loads((OUT/"indice_atlas.json").read_text(encoding="utf-8"))
indice.update({"versao":"v2 append-only","chips_colisao_novos":novos,
  "spans_delta":len(spans),"ids_unicos":len(set(ids))})
(OUT/"indice_atlas_v2.json").write_text(json.dumps(indice,ensure_ascii=False,indent=1),encoding="utf-8")
print(json.dumps({"novos":novos,"spans":len(spans),"unicos":len(set(ids))}))
