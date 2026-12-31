function safeList(){const records=[...window.KOBLLUX_ORB_STATE.records().map(v=>({type:'estado',v})),...window.KOBLLUX_ORB_WORKFLOW.runs().map(v=>({type:'workflow',v}))];
 return records.map(({type,v})=>{const key=ns[type]+v.id;let persisted=null,status='EM_MEMORIA';try{
 const raw=localStorage.getItem(key);if(raw!==null){persisted=bytes(raw);status='LOCALSTORAGE'} }catch{status='STORAGE_INDISPONIVEL'}
 return {key,type,persisted,bytes_json:bytes(JSON.stringify(v)),status,profile:v.perfil,id:v.id,at:v.at||v.inicio,record:v};
 }).sort((a,b)=>String(b.at).localeCompare(String(a.at)));
}