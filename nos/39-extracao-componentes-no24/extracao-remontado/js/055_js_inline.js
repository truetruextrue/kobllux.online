(function(root,factory){const api=factory();if(typeof module!=='undefined'&&module.exports)module.exports=api;else root.KOBLLUX_FILE_ENGINE=api})(globalThis,()=>{
'use strict';
const enc=new TextEncoder,allowed=new Set(['text/plain','application/json','text/markdown','text/css','text/javascript','application/javascript','text/x-python','text/html']);
const hex=b=>[...new Uint8Array(b)].map(x=>x.toString(16).padStart(2,'0')).join('');
async function sha(s){return hex(await globalThis.crypto.subtle.digest('SHA-256',typeof s==='string'?enc.encode(s):s))}
function classify(name,mime){const e=name.split('.').pop().toLowerCase();return ({json:'application/json',md:'text/markdown',txt:'text/plain',css:'text/css',js:'text/javascript',py:'text/x-python',html:'text/html',csv:'text/plain'})[e]||mime||'text/plain'}
function transform(text,mime){if(mime==='application/json'){const v=JSON.parse(text);return {tipo:'json',dados:v}}return {tipo:'texto',dados:text}}
function create(store,profile){const queue=new EventTarget;const receipts=[];let serial=Promise.resolve();async function run(input){
const start=performance.now(),t=new Date().toISOString(),nodes=[],step=async(op,fn)=>{const a=performance.now();try{const result=await fn();nodes.push({opcode_fluxo:op,estado:'PASS',duracao_ms:+(performance.now()-a).toFixed(3)});return result}catch(e){nodes.push({opcode_fluxo:op,estado:'ERRO',tipo:e.name,duracao_ms:+(performance.now()-a).toFixed(3)});throw e}};
let origin,fruto,dependencias=[];try{
origin=await step('0x03',async()=>{const mime=classify(input.name,input.mime);if(!allowed.has(mime)||input.bytes.byteLength>1048576)throw Error('tipo/tamanho');const text=new TextDecoder('utf-8',{fatal:true}).decode(input.bytes);return{sha256:await sha(input.bytes),bytes:input.bytes.byteLength,mime,nome:input.name,origem:'arquivo selecionado',text}});
const p=await step('0x06',()=>{const active=profile();if(input.dep){if(!store.has(input.dep))throw Error('dependência ausente');dependencias=[input.dep]}return{perfil:active.selected||'IDENTIDADE',geometria:active.geometria,cores:active.colors,frequencia:active.frequencia_registro,zpr:active.zpr}});
fruto=await step('0x09',async()=>{const output=transform(origin.text,origin.mime),json=JSON.stringify({origem:origin.sha256,dependencias,perfil:p,output});return{sha256:await sha(json),bytes:enc.encode(json).length,json}});
await step('0x07',()=>{store.put(fruto.sha256,fruto.json);if(store.get(fruto.sha256)!==fruto.json)throw Error('persistência não confirmada')});
const r={id:globalThis.crypto.randomUUID(),inicio:t,estado:'PASS',origem:{...origin,text:undefined},dependencias,fruto:{sha256:fruto.sha256,bytes:fruto.bytes},nos:nodes,duracao_ms:+(performance.now()-start).toFixed(3)};receipts.push(r);return r;
}catch(e){const r={id:globalThis.crypto.randomUUID(),inicio:t,estado:'ERRO',origem:origin?{...origin,text:undefined}:null,dependencias,nos:nodes,erro:e.message};receipts.push(r);return r}}
queue.addEventListener('kobllux:arquivo',e=>{const {input,resolve}=e.detail;serial=serial.then(()=>run(input)).then(resolve)});
return{receive:input=>new Promise(resolve=>{const e=new Event('kobllux:arquivo');Object.defineProperty(e,'detail',{value:{input,resolve}});queue.dispatchEvent(e)}),receipts:()=>structuredClone(receipts)}}
return{create,sha,classify,transform}
});
