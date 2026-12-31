function capture(why){const state=snap(),key=JSON.stringify(state);if(key===last)return;last=key;
 const record={schema:'kobllux.orb.state.v1',id:uuid(),at:new Date().toISOString(),evento:why,...state};
 volatile.set(record.id,record);try{localStorage.setItem(prefix+record.id,JSON.stringify(record));volatile.delete(record.id)}catch{storageOK=false}
 load();render();
}