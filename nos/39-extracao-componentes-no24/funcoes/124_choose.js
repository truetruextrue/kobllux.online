function choose(arch,attempt=0){
 const picked=window.KOB_D7_VOICE.choose(arch,0),list=refresh();
 const norm=x=>String(x||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
 const lang=x=>norm(x).replace(/_/g,'-');
 const cfg=picked.config;
 const profileLang=cfg.speechLang||cfg.lang||'pt-BR';
 const exact=list.find(v=>norm(v.name)===norm(cfg.voice))||list.find(v=>norm(cfg.voice)&&norm(v.name).includes(norm(cfg.voice)));
 const native=list.find(v=>lang(v.lang)===lang(cfg.lang))||list.find(v=>lang(v.lang).startsWith(lang(cfg.lang).split('-')[0]));
 const pt=list.find(v=>lang(v.lang)==='pt-br'&&v.localService)||list.find(v=>lang(v.lang)==='pt-br')||list.find(v=>/^pt/.test(lang(v.lang)));
 // Receipt 2026-12-22: 11 completed segments of 12 Spanish attempts with this voice on True's Android, not all devices.
 const verified=list.find(v=>lang(v.lang)==='es-es'&&norm(v.name)==='espanhol espanha')||list.find(v=>lang(v.lang)==='es-es'&&v.localService);
 const explicit=selected&&list.find(v=>v.voiceURI===selected);
 const first=explicit||(mode==='bllue'?pt:exact||native)||verified||pt||null;
 const candidates=[{voice:first,lang:explicit?lang(explicit.lang):first===verified&&first!==exact&&first!==native?'es-ES':mode==='bllue'?'pt-BR':profileLang,fallback:first===verified&&first!==exact&&first!==native&&!explicit},
 {voice:verified||first,lang:verified?'es-ES':profileLang,fallback:!!verified},
 {voice:verified||first,lang:verified?'es-ES':profileLang,fallback:!!verified}];
 const p=candidates[Math.min(attempt,2)];
 return {...picked,voice:p.voice,spokenLang:p.lang,fallback:p.fallback,mode};
}