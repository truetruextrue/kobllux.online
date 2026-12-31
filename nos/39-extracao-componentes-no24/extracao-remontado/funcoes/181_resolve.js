function resolve(arch,profiles,voices){
 const p=profiles.find(x=>norm(x.nome)===norm(arch))||null;
 const v=voices.find(x=>norm(x.name)===norm(arch)||norm(x.id)===norm(arch))||null;
 return {arch:String(arch),catalog:p?{nome:p.nome,n:p.n,phase:p.fase_proposta_rad,frequency:p.frequencia_registro,colors:p.cores_propostas,geometry_provenance:'proposta no catálogo de 51'}:null,voice:v?{name:v.name,requested:v.voice,lang:safeLang(v.speechLang||v.lang),rate:v.rate,pitch:v.pitch}:null};
}