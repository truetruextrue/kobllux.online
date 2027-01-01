// Runner isolado Painel 2 DUAL: AKATEX_ORIGINAL.js (spec) + AKATEX_PAINEL2_DUAL.js
const fs=require('fs'),path=require('path'),dir=__dirname;
global.window={};
eval(fs.readFileSync(path.join(dir,'AKATEX_ORIGINAL.js'),'utf8'));
const spec=global.window.KBLX_BLUEVOICE_SPEC;
const {VOZES_PAINEL2,ORDEM_PAINEL2}=require(path.join(dir,'AKATEX_PAINEL2_DUAL.js'));
fs.mkdirSync(path.join(dir,'ssml','painel2'),{recursive:true});
const rodada=[];let junto='';
ORDEM_PAINEL2.forEach((k,i)=>{
  const Nome=k.charAt(0).toUpperCase()+k.slice(1);
  const frase=VOZES_PAINEL2[k].frase;
  const ritual=`text/${Nome}/attr/{tone:gold, fx:369}/div/text/${frase}`;
  const r=spec.toSSML(ritual);
  const file=String(i+1).padStart(2,'0')+'_'+k+'.ssml';
  fs.writeFileSync(path.join(dir,'ssml','painel2',file),r.ssml+'\n');
  junto+=`<!-- ${i+1} ${Nome} · ${VOZES_PAINEL2[k].titulo} · hz(no24)=${r.hz} · fonte: Painel 2 DUAL 2026-12-31 22:42 -03 -->\n${r.ssml}\n\n`;
  rodada.push({ordem:i+1,arquetipo:Nome,chave:k,titulo:VOZES_PAINEL2[k].titulo,frase,ritual,tone:r.tone,fx:r.fx,hz_no24:r.hz,ssml:r.ssml,arquivo:'ssml/painel2/'+file});
  console.log(i+1,Nome,'hzNo24='+r.hz,JSON.stringify(frase));
});
fs.writeFileSync(path.join(dir,'ssml','painel2','RODADA_PAINEL2_JUNTO.ssml'),junto);
fs.writeFileSync(path.join(dir,'rodada_painel2.json'),JSON.stringify({rodada,fonte:'Painel 2 DUAL, texto colado 2026-12-31 22:42 -03; HTML KOBLLUX_VIVO linhas 1637-1771 do texto extraído',regua_hz:'bloco AKaTeX Nó 24'},null,2)+'\n');
console.log('OK rodada painel2',rodada.length);
