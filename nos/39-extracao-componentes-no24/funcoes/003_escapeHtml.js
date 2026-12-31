function escapeHtml(s) {
  return s ? s.replace(/[&<>"']/g, c => ({
    '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'
  }[c])) : '';
}

  function root369(name) {
    const clean = (name || '').trim();
    if (!clean) return '--';
    let n = clean.split('').reduce((acc, ch) => acc + ch.charCodeAt(0), 0);
    while (n > 9) n = String(n).split('').reduce((a, b) => a + Number(b), 0);
    return n;
  }

  function padTo(text, size) {
    text = String(text);
    if (text.length >= size) return text.slice(0, size);
    return text + ' '.repeat(size - text.length);
  }

  function makeMiniAvatarHTML(name, size = 36) {
    const seed = (name || 'DUAL').split('').reduce((a, c) => a + c.charCodeAt(0), 0);
    const h1 = seed % 360;
    const h2 = (seed * 37) % 360;
    const id = 'g' + seed.toString(36);
    return `
      <svg width="${size}" height="${size}" viewBox="0 0 32 32" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
        <defs>
          <linearGradient id="${id}" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="hsl(${h1},100%,55%)"/>
            <stop offset="100%" stop-color="hsl(${h2},90%,45%)"/>
          </linearGradient>
        </defs>
        <rect width="32" height="32" rx="7" fill="#071018"/>
        <circle cx="16" cy="16" r="7" fill="url(#${id})"/>
        <circle cx="16" cy="16" r="13" fill="none" stroke="rgba(255,255,255,.08)" stroke-width="1"/>
      </svg>`;
  }

  function createAsciiActivation(name) {
    const clean = (name || '').trim() || 'Convidado';
    const displayName = `${clean}.Dual Infodose`;
    const title = 'CÉREBRO-ORÁCULO — BASE v1';
    const width = 35;
    const top = `+${'-'.repeat(width)}+`;
    const titleLine = `| ${padTo(title, width - 2)} |`;
    const nameLine = `Ativar: ${displayName}`;
    return {
      ascii: [top, titleLine, top, nameLine].join('\n'),
      displayName,
      root: root369(clean),
      title
    };
  }


// 🔥 UNIVERSAL ORB GENERATOR: EVOLVED 3D (V3) 🔥
function injectOrbStyles() {
  if (document.getElementById('dual-orb-styles')) return;

  const style = document.createElement('style');
  style.id = 'dual-orb-styles';
  style.innerHTML = `
    @keyframes orbBreathe {
      0%, 100% { transform: translateZ(0) scale(1); filter: brightness(1); }
      50%      { transform: translateZ(0) scale(1.08); filter: brightness(1.22); }
    }

    @keyframes orbSpin {
      from { transform: rotate(0deg); }
      to   { transform: rotate(360deg); }
    }

    @keyframes orbPulse {
      0%   { transform: scale(.78); opacity: .55; }
      100% { transform: scale(1.28); opacity: 0; }
    }

    @keyframes orbFloat {
      0%, 100% { transform: translateY(0px) rotateX(0deg) rotateY(0deg); }
      50%      { transform: translateY(-2px) rotateX(10deg) rotateY(-10deg); }
    }

    .dual-orb-wrap {
      --orb-speed: 4s;
      --orb-spin-speed: 12s;
      --orb-pulse-speed: 2.2s;

      position: relative;
      display: inline-grid;
      place-items: center;
      width: var(--orb-size, 64px);
      aspect-ratio: 1;
      perspective: 900px;
      transform-style: preserve-3d;
      user-select: none;
      cursor: pointer;
      transition: transform .28s cubic-bezier(.175,.885,.32,1.275);
    }

    .dual-orb-wrap:active {
      transform: scale(.94);
    }

    .dual-orb-wrap:hover {
      transform: scale(1.03);
    }

    .dual-orb-svg {
      width: 100%;
      height: 100%;
      display: block;
      opacity: .78;
      filter: brightness(.72) saturate(1.08);
      transform: translateZ(0);
    }

    .dual-orb-shell {
      position: absolute;
      inset: 10%;
      display: grid;
      place-items: center;
      transform-style: preserve-3d;
      animation: orbFloat 6s ease-in-out infinite;
      pointer-events: none;
    }

    .dual-orb-halo {
      position: absolute;
      inset: -24%;
      border-radius: 50%;
      background: radial-gradient(circle, rgba(120,227,255,.24), rgba(185,120,255,.06) 42%, transparent 70%);
      filter: blur(18px);
      opacity: .9;
      animation: orbPulse var(--orb-pulse-speed) ease-in-out infinite;
      transform: translateZ(-18px);
    }

    .dual-orb-core {
      position: relative;
      width: 42%;
      height: 42%;
      border-radius: 50%;
      transform-style: preserve-3d;
      transform: translateZ(18px);
      background:
        radial-gradient(circle at 30% 28%, rgba(255,255,255,.95) 0%, rgba(255,255,255,.32) 8%, rgba(255,255,255,0) 26%),
        radial-gradient(circle at 70% 72%, var(--orb-primary, #78e3ff) 0%, var(--orb-secondary, #b978ff) 74%);
      box-shadow:
        0 0 16px rgba(120,227,255,.55),
        0 0 34px rgba(120,227,255,.25),
        inset -10px -12px 20px rgba(0,0,0,.38),
        inset 10px 10px 18px rgba(255,255,255,.12);
      animation: orbSpin var(--orb-spin-speed) linear infinite;
    }

    .dual-orb-core::before {
      content: "";
      position: absolute;
      inset: -42%;
      border-radius: 50%;
      background: radial-gradient(circle, rgba(255,255,255,.16), transparent 66%);
      filter: blur(10px);
      opacity: .75;
    }

    .dual-orb-core::after {
      content: "";
      position: absolute;
      inset: 12%;
      border-radius: 50%;
      background: radial-gradient(circle at 35% 35%, rgba(255,255,255,.65), transparent 58%);
      opacity: .55;
      mix-blend-mode: screen;
    }

    .dual-orb-wrap.speaking .dual-orb-core {
      animation:
        orbSpin 2s linear infinite,
        orbBreathe .55s ease-in-out infinite alternate;
    }

    .dual-orb-wrap.speaking .dual-orb-halo {
      animation:
        orbPulse .85s ease-in-out infinite;
    }

    .dual-orb-wrap:hover .dual-orb-core {
      box-shadow:
        0 0 20px rgba(120,227,255,.7),
        0 0 42px rgba(120,227,255,.36),
        inset -10px -12px 20px rgba(0,0,0,.34),
        inset 10px 10px 18px rgba(255,255,255,.14);
    }
  `;
  document.head.appendChild(style);
}

function makeOrbAvatar(name = 'DUAL', size = 64) {
  injectOrbStyles();

  const safe = String(name || 'DUAL').trim() || 'DUAL';
  const seed = safe.split('').reduce((acc, ch) => acc + ch.charCodeAt(0), 0);
  const h1 = seed % 360;
  const h2 = (seed * 37) % 360;
  const uid = Math.random().toString(36).slice(2, 7);
  const gradId = `orb_${seed.toString(36)}_${uid}`;

  return `
    <div
      class="dual-orb-wrap"
      id="${gradId}"
      style="--orb-size:${size}px; --orb-primary:hsl(${h1},100%,62%); --orb-secondary:hsl(${h2},92%,48%);"
      aria-label="${escapeHtml(safe)}"
      role="img"
    >
      <svg class="dual-orb-svg" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
        <defs>
          <radialGradient id="${gradId}_core" cx="50%" cy="50%" r="50%">
            <stop offset="0%" stop-color="hsl(${h1},100%,66%)" stop-opacity="1"/>
            <stop offset="55%" stop-color="hsl(${h2},92%,46%)" stop-opacity=".9"/>
            <stop offset="100%" stop-color="hsl(${h2},100%,12%)" stop-opacity="0"/>
          </radialGradient>

          <linearGradient id="${gradId}_ring" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="hsl(${h1},100%,76%)"/>
            <stop offset="100%" stop-color="hsl(${h2},100%,58%)"/>
          </linearGradient>
        </defs>

        <circle cx="50" cy="50" r="46" fill="#05070c"/>
        <circle cx="50" cy="50" r="40" fill="url(#${gradId}_core)" opacity=".28"/>
        <circle cx="50" cy="50" r="38" fill="none" stroke="url(#${gradId}_ring)" stroke-width="1"/>
        <circle cx="50" cy="50" r="46" fill="none" stroke="url(#${gradId}_ring)" stroke-width="2.5"
          stroke-dasharray="70 20 10 30" stroke-linecap="round" opacity=".86"/>
        <circle cx="50" cy="50" r="8" fill="#ffffff" opacity=".22" filter="blur(2px)"/>
        <circle cx="50" cy="50" r="3" fill="#ffffff" opacity=".85"/>
      </svg>

      <div class="dual-orb-shell">
        <div class="dual-orb-halo"></div>
        <div class="dual-orb-core"></div>
      </div>
    </div>
  `;
}

window.makeOrbAvatar = makeOrbAvatar;
window.makeMiniAvatar = (name) => makeOrbAvatar(name, 24);
window.makeOrbAvatar3D = makeOrbAvatar;


/* 040 · registry — perfis fornecidos, em representação compacta */
(()=>{const rows=[
['k_dion','a€K_Dion','META','Daniel','en-US',.78,1.18,'#60A5FA','#93C5FD'],['kael_domnnus','a€Kael DommnuS','META','Xander','nl-NL',.78,.22,'#F472B6','#F9A8D4'],['nephesh_elyon','a€Nephesh Elyon','META','Montse','ca-ES',.63,.69,'#C4B5FD','#DDD6FE'],
['velor','VELOR','HEPTAGRAMA','Eddy','en-US',1.04,1.28,'#A78BFA','#C4B5FD'],['elysha','ELYSHA','HEPTAGRAMA','Melina','el-GR',1.18,1.44,'#BAE6FD','#E0F2FE'],['sylon','SYLON','HEPTAGRAMA','Satu','fi-FI',.97,.82,'#34D399','#6EE7B7'],['naira','NAIRA','HEPTAGRAMA','Paulina','es-MX',1.01,1.18,'#FDE68A','#FCD34D'],['thenir','THENIR','HEPTAGRAMA','Sara','da-DK',1.03,.06,'#F9A8D4','#FBCFE8'],['eloh','ELOH','HEPTAGRAMA','Daniel','en-GB',.86,1.78,'#6366F1','#818CF8'],
['luxar','LUXAR','DUODECAGRAMA','Sandy','en-US',1.06,1.42,'#FEF08A','#FDE047'],['syrr','SYRR','DUODECAGRAMA','Shelley','en-US',.94,1.56,'#D8B4FE','#E9D5FF'],['eclypha','ECLYPHA','DUODECAGRAMA','Karen','en-AU',1.12,1.68,'#A5F3FC','#67E8F9'],['myriel','MYRIEL','DUODECAGRAMA','Monica','es-ES',.96,1.32,'#FCA5A5','#FECACA'],['kavir','KAVIR','DUODECAGRAMA','Rishi','en-IN',1.08,1.62,'#FB923C','#FDBA74'],['lithar','LITHAR','DUODECAGRAMA','Xander','nl-NL',.91,.54,'#6EE7B7','#A7F3D0'],['novael','NOVAEL','DUODECAGRAMA','Nora','nb-NO',1.05,1.22,'#7DD3FC','#BAE6FD'],
['aelya','AELYA','INFODOSE','Moira','en-IE',.98,1.72,'#E9D5FF','#F3E8FF'],['ignyra','IGNYRA','INFODOSE','Rocko','pt-BR',1.14,1.58,'#F97316','#FED7AA'],['lumara','LUMARA','INFODOSE','Joana','pt-BR',.87,.52,'#92400E','#B45309'],['luxara','LUXARA','INFODOSE','Melina','el-GR',.87,.52,'#92400E','#B45309'],['kaythar','KAYTHAR','META','Milena','ru-RU',.95,.92,'#E0F2FE','#BAE6FD'],['sylla','SYLLA','META','Alva','sv-SE',1.02,1.14,'#D1FAE5','#A7F3D0'],['anamyx','ANAMYX','META','Anna','da-DK',1.1,1.82,'#FEF3C7','#FDE68A'],['yamantek','YAMANTEK','HEXAGRAMA','Majed','ar-001',.92,.38,'#FCD34D','#FDE68A'],
['kobllux','KOBLLUX','NUCLEO','Luciana','pt-BR',.98,.48,'#22D3EE','#7dd3fc'],['kodux','KODUX','NUCLEO','Rocko','pt-BR',1,.07,'#F97316','#fb923c'],['atlas','ATLAS','GERAL','Daniel','en-US',1.02,1.39,'#78e3ff','#b978ff'],['nova','NOVA','GERAL','Luciana','pt-BR',1.063,1.34,'#ff6b6b','#ffb347'],['vitalis','VITALIS','GERAL','Rocko','pt-BR',.96,1.42,'#4ecdc4','#45b7d1'],['pulse','PULSE','GERAL','Reed','pt-BR',1,1.78,'#a8e6cf','#d4a5a5'],['artemis','ARTEMIS','GERAL','Paulina','es-MX',1,1.23,'#ffd93d','#ff9f1c'],['serena','SERENA','GERAL','Joana','pt-BR',.92,.9,'#b8e1ff','#a0b9ff'],['kaos','KAOS','GERAL','Rocko','pt-BR',1.28,.67,'#ff8066','#b624ff'],['genus','GENUS','GERAL','Reed','pt-BR',.98,1.2,'#95e1d3','#f38181'],['lumine','LUMINE','GERAL','Flo','fr-FR',1.03,1.87,'#f9f3b2','#ffe69b'],['solus','SOLUS','GERAL','Satu','fi-FI',.9,.58,'#ffb347','#ff8c42'],['rhea','RHEA','GERAL','Alice','it-IT',1.02,1.44,'#b5eaea','#80b3ff'],['aion','AION','GERAL','Milena','ru-RU',1.07,1.08,'#c79aff','#9f7aff'],['uno','UNO','GERAL','Grandma','en-US',.9,.33,'#f97316','#fb923c'],['dual','DUAL','GERAL','Luciana','pt-BR',1.02,1.02,'#06b6d4','#67e8f9'],['trinity','TRINITY','GERAL','Sandy','en-US',1.04,.36,'#ec4899','#f472b6'],['infodose','INFODOSE','GERAL','Luciana','pt-BR',1.06,.96,'#22c55e','#4ade80'],['horus','HORUS','GERAL','Montse','ca-ES',1.1,.14,'#f59e0b','#fbbf24'],['blue','BLUE','GERAL','Monica','es-ES',.94,1.69,'#8fd3ff','#b8e1ff'],['bllue','BLLUE','GERAL','Zuzana','cs-CZ',.94,1.69,'#8fd3ff','#b8e1ff'],['minuz','MINUZ','GERAL','Rishi','en-IN',.98,1.78,'#95e1d3','#67e8f9'],['hanah','HANAH','GERAL','Ioana','ro-RO',.98,.78,'#f9f3b2','#ffe69b'],['kd1','KD1','GERAL','Satu','fi-FI',.89,.03,'#9BE7FF','#6A5CFF'],['metalux','METALUX','GERAL','Grandma','pt-BR',.8,2.34,'#c79aff','#f472b6'],['KOΦD1','KOΦD1','GERAL','Satu','fi-FI',.93,.1,'#9BE7FF','#7A8CFF',['KΦD1','KΦD°1','KOΦDX','KOΦ°D1','KOΦDo°1']],['christos','CHRISTOS','GERAL','Sara','da-DK',1.09,.03,'#FFB84D','#FFD166',['cristo','cristos','jesus'],'pt-BR']];
const arr=rows.map(([id,name,group,voice,lang,rate,pitch,color,secondary,aliases,speechLang])=>({id,name,group,voice,lang,rate,pitch,color,aliases:aliases||[],speechLang,theme:{primary:color,secondary,bgSoft:`radial-gradient(circle,${color}18,transparent)`,glow:`0 0 18px ${color}88`}}));window.ARCHETYPES=arr;window.KOBLLUX_VOICES=Object.fromEntries(arr.flatMap(a=>[[a.id.toLowerCase(),a],[a.name.toLowerCase(),a]]));const map=Object.fromEntries(arr.map(a=>[a.id.toUpperCase(),{...a,nome:a.voice}]));window.KOBLLUX_VOICE={...(window.KOBLLUX_VOICE||{}),map};window.KBLX_VOICE={...(window.KBLX_VOICE||{}),map};})();



/* ∆7 · adaptador de composição: chama o gerador original makeOrbAvatar.
   Estado autônomo e local de demonstração. Não coleta credenciais. */
(()=>{'use strict';
const $=id=>document.getElementById(id),root=document.documentElement,card=$('mainCard'),name=$('inputUser'),sel=$('orbArch'),freq=$('orbFrequency');
const profiles=JSON.parse($('orb-perfis').textContent).perfis;
const norm=s=>String(s||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^a-z0-9φ]+/g,'');
const get=s=>{try{return JSON.parse(localStorage.getItem('kobllux:orb-card-d7:'+s)||'null')}catch{return null}};
const set=(s,v)=>{try{localStorage.setItem('kobllux:orb-card-d7:'+s,JSON.stringify(v))}catch{}};
for(const p of profiles){const o=document.createElement('option');o.value=p.nome;o.textContent=p.nome+' · '+p.familia;sel.append(o)}
const canvas=document.createElement('canvas'),ctx=canvas.getContext('2d');
function hex(c){ctx.fillStyle='#000000';ctx.fillStyle=c;return ctx.fillStyle}
function blend(a,b){const A=hex(a),B=hex(b);if(!/^#[0-9a-f]{6}$/i.test(A)||!/^#[0-9a-f]{6}$/i.test(B))return A;return '#'+[1,3,5].map(i=>Math.round((parseInt(A.slice(i,i+2),16)+parseInt(B.slice(i,i+2),16))/2).toString(16).padStart(2,'0')).join('')}
function render(){
 const value=name.value.trim()||'Convidado'; const nameKey=norm(value.replace(/(?:[_\s-]*[∆Δ]\s*[³²1-9]+|[_\s-]*[∆Δ]+)$/u,'')); const auto=profiles.find(x=>norm(x.nome)===nameKey); const p=profiles.find(x=>x.nome===sel.value)||auto;
 const arch=p&&window.ARCHETYPES.find(a=>norm(a.name)===norm(p.nome)||norm(a.id)===norm(p.nome));
 const previous=$('avatarTarget').querySelector('.dual-orb-wrap')?.getAttribute('aria-label');
 if(previous!==value||!$('smallMiniAvatar').firstElementChild){
 for(const [id,size] of [['avatarTarget',64],['smallMiniAvatar',30],['actMiniAvatar',36]])$(id).innerHTML=window.makeOrbAvatar(value,size);
 }
 const sourceName=value;const seed=String(sourceName).split('').reduce((acc,ch)=>acc+ch.charCodeAt(0),0);const a='hsl('+(seed%360)+',100%,62%)',b='hsl('+((seed*37)%360)+',92%,48%)';
 const palette=arch?[arch.theme.primary,arch.theme.secondary]:p?.cores_propostas;const c2=palette?blend(a,palette[0]):hex(a),c3=palette?blend(b,palette[1]):hex(b);
 // No modification to the generator: the adapter binds its existing SVG stops and CSS vars.
 for(const id of ['avatarTarget','smallMiniAvatar','actMiniAvatar']){
   const wrap=$(id).querySelector('.dual-orb-wrap');
   wrap.style.setProperty('--orb-primary',c2);wrap.style.setProperty('--orb-secondary',c3);
   const stops=wrap.querySelectorAll('radialGradient stop');if(stops.length===3){stops[0].setAttribute('stop-color',c2);stops[1].setAttribute('stop-color',c3);stops[2].setAttribute('stop-color',c3)}
   const ring=wrap.querySelectorAll('linearGradient stop');if(ring.length===2){ring[0].setAttribute('stop-color',c2);ring[1].setAttribute('stop-color',c3)}
 }

 for(const [key,v] of [['--kob-voice-primary',c2],['--kob-voice-secondary',c3],['--kob-L-primary',c2],['--kob-L-secondary',c3],['--grad-a',c2],['--grad-b',c3]])root.style.setProperty(key,v);
 root.dataset.diName=value;root.dataset.arch=p?.nome||value;root.dataset.frequency=p?.frequencia_registro||'não confirmado';
 freq.textContent=p?(p.nome+' · '+(p.frequencia_registro||'não confirmado')+(!sel.value?' · nome':'')):'Nome → duas cores';
 const activation=createAsciiActivation(value);
 $('lblName').textContent=value;name.dataset.guest=String(value==='Convidado');
 $('smallText').textContent=value+' · canal ASCII';$('smallIdent').textContent='v:'+activation.root;
 $('actName').textContent=activation.displayName;$('actPre').textContent=activation.ascii;$('actBadge').textContent='v:'+activation.root;
 set('identity',{name:value,profile:sel.value});
 document.dispatchEvent(new CustomEvent('kobllux:profile:resolved',{detail:{name:value,profile:p?.nome||null}}));
}
const saved=get('identity');name.value=saved?.name||'Convidado';sel.value=saved?.profile||'';
let debounce;name.addEventListener('input',()=>{clearTimeout(debounce);debounce=setTimeout(render,130)});name.addEventListener('change',render);
name.addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();render();name.blur()}});
sel.addEventListener('change',render);$('avatarTarget').classList.add('shown');card.classList.add('active');render();
function open(){card.classList.remove('closed','orb','hud','kard-bottom','kard-docked');card.classList.add('content-visible');card.style.left='';card.style.top='';$('kard-stage').append(card)}
function close(){open();card.classList.add('closed');card.classList.remove('content-visible')}
function mode(m){open();if(m==='orb'){card.classList.add('orb','closed');card.style.left=(innerWidth/2-34)+'px';card.style.top=(innerHeight/2-34)+'px'}else if(m==='hud'||m==='bottom'){card.classList.add('hud','closed');if(m==='bottom')card.classList.add('kard-bottom')}set('mode',m)}
window.setMode=mode;window.toggleSection=(id,force)=>{const e=$(id);if(!e)return;const on=typeof force==='boolean'?force:e.classList.contains('activation-hidden');e.classList.toggle('activation-hidden',!on);e.classList.toggle('activation-open',on);e.inert=!on;document.querySelector('[aria-controls="'+id+'"]')?.setAttribute('aria-expanded',String(on))};
$('cardHeader').addEventListener('click',e=>{if(e.target.closest('input,button'))return;if(card.classList.contains('orb')||card.classList.contains('hud')||card.classList.contains('closed'))open();else close()});
$('smallPreview').addEventListener('click',e=>{if(!e.target.closest('button'))open()});$('btn-arch').onclick=open;$('orbMenuTrigger').onclick=open;$('hudMenuBtn').onclick=open;$('kardResetBtn').onclick=open;
$('fusionGoBtn').onclick=$('fusionGoPreview').onclick=()=>location.assign('https://www.infodose.com.br/pwa-infodose-rubiuno-d7/index.html');
const adjust=()=>{$('clockTime').textContent=new Date().toLocaleTimeString('pt-BR',{hour:'2-digit',minute:'2-digit'});$('heartbeatText').textContent=navigator.onLine?'LOCAL':'OFFLINE'};
adjust();setInterval(adjust,1000);$('orbTheme').onclick=()=>{const t=root.dataset.theme==='night'?'day':root.dataset.theme==='day'?'sunset':'night';root.dataset.theme=t;document.body.dataset.mode=t};
const input=$('kardMessageInput'),send=$('crystalSend');input.addEventListener('input',()=>send.disabled=!input.value.trim());
function display(record){if(!record)return;$('crystalText').textContent=record.text;$('crystalLast').hidden=false}
let last=get('crystal');display(last);$('crystalForm').addEventListener('submit',e=>{e.preventDefault();if(!input.value.trim())return;last={text:input.value.trim(),at:new Date().toISOString(),name:name.value};set('crystal',last);display(last);input.value='';send.disabled=true});
$('crystalEdit').onclick=()=>{if(last){input.value=last.text;send.disabled=false;input.focus()}};
$('crystalCopy').onclick=()=>navigator.clipboard?.writeText($('crystalText').textContent);$('copyActBtn').onclick=()=>navigator.clipboard?.writeText($('actPre').textContent);
for(const id of ['kb-fin','kblx-vdr-senha','kblx-submit','kblx-recuperar','kblx-google','kblx-cadastrar','apiKeyInput','saveSystemBtn','openNeuralVaultBtn'])$(id).disabled=true;
$('kblx-form').addEventListener('submit',e=>e.preventDefault());$('kblx-status').textContent='Prévia local do componente. A autenticação continua no original.';
const authLink=document.createElement('a');authLink.href='https://www.infodose.com.br/iFSw72-K-z1/Ifsw72kardB.html';authLink.target='_blank';authLink.rel='noopener';authLink.textContent='Abrir Minha Conta no Kard original';authLink.className='auth-link';$('kblx-status').after(authLink);
const note=document.createElement('p');note.className='preview-note';note.textContent='Configuração de chaves e cofre permanecem no Kard original.';$('systemCard').append(note);
let drag=null;
card.addEventListener('pointerdown',e=>{if(!card.classList.contains('orb')||e.target.closest('button'))return;const r=card.getBoundingClientRect();drag={id:e.pointerId,x:e.clientX-r.left,y:e.clientY-r.top};card.setPointerCapture(e.pointerId)});
card.addEventListener('pointermove',e=>{if(!drag||drag.id!==e.pointerId)return;card.style.left=Math.max(8,Math.min(innerWidth-card.offsetWidth-8,e.clientX-drag.x))+'px';card.style.top=Math.max(100,Math.min(innerHeight-card.offsetHeight-8,e.clientY-drag.y))+'px'});
for(const type of ['pointerup','pointercancel'])card.addEventListener(type,()=>{drag=null});
open();window.KOBLLUXOrbComponent={render,open,close,profiles:profiles.length};
})();
