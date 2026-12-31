function parseAKaTeX(ritual){
 var out={archetype:null,attrs:{tone:'blue',fx:null},text:''};
 if(!ritual||typeof ritual!=='string')return out;
 var am=ritual.match(/text\/([A-Za-z0-9_]+)/)||ritual.match(/^([A-Za-z0-9_]+)\b/);
 if(am)out.archetype=am[1];
 var tm=ritual.match(/\/tone\/([a-zA-Z0-9_]+)/); if(tm)out.attrs.tone=tm[1];
 var attr=ritual.match(/attr\/\{([^}]+)\}