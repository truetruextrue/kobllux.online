function synthesize(name,selected){
 const p=profileMap.get(selected),exact=canonical.has(selected),legacy=engine.calc(name,exact?selected.toLowerCase():'kobllux');
 // For all 51 profiles the geometry and color input is the catalog. The ZPR registry stays separate.
 const n=Number.isInteger(p?.n)&&p.n>0&&p.n<=24?p.n:1,phase=Number.isFinite(p?.fase_proposta_rad)?p.fase_proposta_rad:0;
 const palette=p?.cores_propostas?.every(validColor)?p.cores_propostas:null;
 const colors=palette?['#ffffff',palette[0],blend(palette[0],legacy.hex[1]),blend(palette[1],legacy.hex[2])]:legacy.hex;
 const chosen={...legacy,arch:p?.nome||'IDENTIDADE',hex:colors};
 return {selected:p?.nome||null,name,seed:legacy.seed,geometria:{n,phase,simbolo:p?.simbolo_historico_ou_antologia??null,latex:p?.latex_proposto??null},colors,frequencia_registro:p?.frequencia_registro??'não confirmado',zpr:exact?{opcode:legacy.opcode,hz:legacy.hz,times:legacy.times,chain:legacy.chain}:null,visual:{periods:legacy.times,source:exact?'ZPR v18':'ZPR v18 · geometria base / ritmo de referência'},chosen};
}