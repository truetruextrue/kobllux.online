/* Mônada Equilíbrio 01: documentos grandes sob demanda, mesma origem. */
(() => {
  'use strict';
  const core = window.IFSWCore;
  const paths = Object.freeze({
    'g39-payloads': 'kard-b/payloads/53-g39-payloads.json',
    'd50-source-assets': 'kard-b/payloads/54-d50-source-assets.json'
  });
  const pending = new Map();
  core.balancePayload = (id, strict = false) => {
    if (!Object.hasOwn(paths, id)) return Promise.reject(new Error('Payload desconhecido'));
    if (!pending.has(id)) {
      pending.set(id, fetch(new URL(paths[id], document.baseURI), {credentials:'same-origin'})
        .then(r => { if(!r.ok)throw new Error('Payload HTTP '+r.status); return r.text(); })
        .then(raw => {
          const value=JSON.parse(raw);
          if(!value || typeof value!=='object' || Array.isArray(value)) throw new Error('Formato do payload');
          const slot=document.getElementById(id);
          if(slot)slot.textContent=raw;
          return value;
        })
        .catch(err => { pending.delete(id); throw err; }));
    }
    return strict ? pending.get(id) : pending.get(id).catch(()=>({}));
  };
})();
