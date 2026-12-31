(()=>{
"use strict";
 const K=[
 ['atlas','ATLAS','ATL','0x02',432,'#c9a84c',0],['nova','NOVA','NOV','0x03',528,'#ffc850',0],
 ['vitalis','VITALIS','VIT','0x09',396,'#ff6b35',1],['pulse','PULSE','PUL','0x0B',528,'#00e5ff',2],
 ['artemis','ARTEMIS','ART','0x05',417,'#64dc64',3],['serena','SERENA','SER','0x0A',639,'#ffa0b4',2],
 ['kaos','KAOS','KAO','0x04',285,'#ff3c3c',1],['genus','GENUS','GEN','0x09',741,'#a078ff',1],
 ['lumine','LUMINE','LUM','0x07',852,'#ffdc00',2],['solus','SOLUS','SOL','0x08',963,'#b4b4dc',0],
 ['rhea','RHEA','RHE','0x0A',639,'#50c8c8',2],['aion','AION','AIO','0x09',432,'#c8a050',0],
 ['kodux','KODUX','KOD','0x02',528,'#50b4ff',1],['bllue','BLLUE','BLL','0x0B',432,'#3ab6ff',2],
 ['jesus','JESUS','JES','0x07',777,'#ffffff',3],['kobllux','KOBLLUX','KBL','0x0C',777,'#f0c060',3]
 ];
 const IDS=K.map(k=>k[0]);
 const n=(s)=>String(s??'');
 const hash=(s)=>{let x=0x9e3779b9;for(let i=0;i<s.length;i++)x=Math.imul(x^s.charCodeAt(i),2654435761);return(x^(x>>>16))>>>0;};
 const hue=(c)=>{const m=/^#?([0-9a-f]{6})$/i.exec(c||'');if(!m)return 190;let r=parseInt(m[1].slice(0,2),16),g=parseInt(m[1].slice(2,4),16),b=parseInt(m[1].slice(4,6),16),mx=Math.max(r,g,b),mn=Math.min(r,g,b);if(mx===mn)return 190;let h=mx===r?((g-b)/(mx-mn))%6:mx===g?(b-r)/(mx-mn)+2:(r-g)/(mx-mn)+4;return Math.round((h*60+360)%360);};
 const hex=(h,s,l)=>{s/=100;l/=100;const k=x=>(x+h/30)%12,a=s*Math.min(l,1-l),f=x=>l-a*Math.max(-1,Math.min(k(x)-3,Math.min(9-k(x),1))),b=x=>Math.round(255*x).toString(16).padStart(2,'0');return '#'+b(f(0))+b(f(8))+b(f(4));};
 const safeName=(x)=>n(x).slice(0,80).trim()||'DUAL';
 const validArch=(x)=>IDS.includes(x)?x:'kobllux';

 function calc(name,arch){const ix=IDS.indexOf(validArch(arch)),a=K[ix],r=K[(ix+7)%K.length];let h=[0,hash(name)%360,hue(a[5]),hue(r[5])];for(let p=0;p<3;p++){const q=[0];for(let i=1;i<4;i++){const pr=h[i-1],nx=h[(i+1)%4];q[i]=Math.round(( ((pr+1134)%360)+((nx*137)%1134%360)+(pr*3+nx*6+i*9+7)%360 )/3)%360;}h=q;}
  const rates=[396,432,528,594,639,672,741,777,852,963];return {name,arch,face:a[6]+1,opcode:a[3],hz:a[4],seed:hash(name),hex:['#ffffff',hex(h[1],95,62),hex(h[2],100,60),hex(h[3],75,32)],times:[9.99,rates[hash(name)%10]/100,a[4]/100,r[4]/100],chain:'1134x137',nebula:r[1]};}

 const createOrb=(size,live=false)=>{const d=document.createElement('span');d.className='kbu-orb'+(live?' kbu-live':'');d.style.setProperty('--kbu-s',size+'px');d.setAttribute('role','img');d.setAttribute('aria-label','ORBE 4 camadas '+result.arch.toUpperCase());
   const colors=result.hex;[0,1,2,3].forEach((i)=>{const layer=document.createElement('span');layer.className='kbu-layer';const insets=['7%','19%','31%','42%'];layer.style.setProperty('--ins',insets[i]);layer.style.setProperty('--line',colors[3-i]);layer.style.setProperty('--fill',colors[3-i]);layer.style.setProperty('--dur',result.times[3-i]+'s');layer.style.setProperty('--rim',result.times[i]*1.7+'s');layer.style.setProperty('--direction',i%2?'reverse':'normal');if(i<3){const dot=document.createElement('span');dot.className='kbu-dot';layer.appendChild(dot);}d.appendChild(layer)});const eye=document.createElement('span');eye.className='kbu-eye';d.appendChild(eye);return d;};

let result;window.KOBLLUX_ZPR_COMPONENT=Object.freeze({calc,render:function(node,state,size=64){result=state;node.replaceChildren(createOrb(size,false));}});
})();
/* Esqueleto de dados ∆7 · camada separada da fonte. */
(()=>{'use strict';
const $=id=>document.getElementById(id),r=document.documentElement,engine=window.KOBLLUX_ZPR_COMPONENT;
const profiles=JSON.parse($('orb-perfis').textContent).perfis;
const canonical=new Set(['ATLAS','NOVA','VITALIS','PULSE','ARTEMIS','SERENA','KAOS','GENUS','LUMINE','SOLUS','RHEA','AION','KODUX','BLLUE','JESUS','KOBLLUX']);
const validColor=v=>/^#[0-9a-f]{6}$/i.test(String(v));
const blend=(a,b)=>'#'+[1,3,5].map(i=>Math.round(parseInt(a.slice(i,i+2),16)*.75+parseInt(b.slice(i,i+2),16)*.25).toString(16).padStart(2,'0')).join('');

const profileMap=new Map(profiles.map(p=>[p.nome,p]));
let state=null;
function synthesize(name,selected){
 const p=profileMap.get(selected),exact=canonical.has(selected),legacy=engine.calc(name,exact?selected.toLowerCase():'kobllux');
 // For all 51 profiles the geometry and color input is the catalog. The ZPR registry stays separate.
 const n=Number.isInteger(p?.n)&&p.n>0&&p.n<=24?p.n:1,phase=Number.isFinite(p?.fase_proposta_rad)?p.fase_proposta_rad:0;
 const palette=p?.cores_propostas?.every(validColor)?p.cores_propostas:null;
 const colors=palette?['#ffffff',palette[0],blend(palette[0],legacy.hex[1]),blend(palette[1],legacy.hex[2])]:legacy.hex;
 const chosen={...legacy,arch:p?.nome||'IDENTIDADE',hex:colors};
 return {selected:p?.nome||null,name,seed:legacy.seed,geometria:{n,phase,simbolo:p?.simbolo_historico_ou_antologia??null,latex:p?.latex_proposto??null},colors,frequencia_registro:p?.frequencia_registro??'não confirmado',zpr:exact?{opcode:legacy.opcode,hz:legacy.hz,times:legacy.times,chain:legacy.chain}:null,visual:{periods:legacy.times,source:exact?'ZPR v18':'ZPR v18 · geometria base / ritmo de referência'},chosen};
}
function draw(s){
 const {n,phase}=s.geometria;let path='';
 for(let i=0;i<=360;i++){const t=i*Math.PI/180,rad=43*Math.cos(n*t),x=50+rad*Math.cos(t+phase),y=50+rad*Math.sin(t+phase);path+=(i?'L':'M')+x.toFixed(2)+' '+y.toFixed(2)+' ';}
 $('orb-geo-path').setAttribute('d',path);
}
function sync(){
 const s=synthesize(r.dataset.diName||'Convidado',profileMap.has(r.dataset.arch)?r.dataset.arch:null);state=s;
 const c=s.colors;
 const vars={'--kob-L-primary':c[2],'--kob-L-secondary':c[3],'--kob-voice-primary':c[2],'--kob-voice-secondary':c[3],'--kb-c1':c[0],'--kb-c2':c[2],'--kb-c3':c[3],'--kb-c4':c[3],'--orb-n':String(s.geometria.n),'--orb-phase':s.geometria.phase+'rad','--orb-hz':String(s.frequencia_registro),'--orb-t1':s.visual.periods[0]+'s','--orb-t2':s.visual.periods[1]+'s','--orb-t3':s.visual.periods[2]+'s','--orb-t4':s.visual.periods[3]+'s'};
 for(const [key,v] of Object.entries(vars))if(r.style.getPropertyValue(key)!==v)r.style.setProperty(key,v);
 const target=$('avatarTarget');engine.render(target,s.chosen,64);
 target.dataset.kbuArch=s.selected||'identidade';target.dataset.seed=String(s.seed);target.dataset.geometry=String(s.geometria.n);
 $('orb-data').textContent=(s.selected||'IDENTIDADE')+' · n='+s.geometria.n+' · '+s.frequencia_registro;
 $('orb-source').textContent=s.zpr?'ZPR '+s.zpr.opcode+' · '+s.zpr.hz+' Hz (registro original)':'Catálogo visual · sem opcode ZPR confirmado';
 draw(s);
 // The CSS export uses only validated profile properties; metadata is JSON, never interpolated as arbitrary code.
 state={...s,variables:vars};delete state.chosen;
}
document.addEventListener('kobllux:profile:resolved',sync);sync();
$('orb-css-export').addEventListener('click',()=>{const safe=Object.fromEntries(Object.entries(state.variables).filter(([k])=>k!=='--orb-hz'));const css=':root {\n'+Object.entries(safe).map(([k,v])=>'  '+k+': '+v+';').join('\n')+'\n}';const blob=new Blob([css],{type:'text/css'});const u=URL.createObjectURL(blob),a=document.createElement('a');a.href=u;a.download='kobllux-esqueleto-d7.css';a.click();setTimeout(()=>URL.revokeObjectURL(u),500)});
window.KOBLLUX_PROFILE_SKELETON=Object.freeze({synthesize,current:()=>JSON.parse(JSON.stringify(state))});
})();
