function snap(){
 const s=window.KOBLLUX_PROFILE_SKELETON.current(),orb=get('avatarTarget').querySelector('.kbu-orb'),path=get('orb-geo-path').getAttribute('d');
 const spheres=[...orb?.querySelectorAll('.hud-profile-sphere')||[]];
 const profile=s.selected||'IDENTIDADE';
 return {perfil:profile,seed:s.seed,geometria:s.geometria,cores:s.colors.slice(),frequencia_catalogo:s.frequencia_registro,
  zpr:s.zpr?{opcode:s.zpr.opcode,hz:s.zpr.hz,chain:s.zpr.chain}:null,
  opcode_status:s.zpr?'REGISTRO_ZPR':'NAO_CONFIRMADO',
  ui:{modo:card.classList.contains('kard-bottom')?'BOTTOM':card.classList.contains('hud')?'HUD':card.classList.contains('orb')?'ORB':card.classList.contains('closed')?'COMPACTO':'CARD',tema:root.dataset.theme,painel:window.KOBLLUX_HUD_PANELS.state().active||'nenhum'},
  orb:{camadas:orb?.querySelectorAll('.kbu-layer').length||0,esferas:spheres.length,
   mesma_geometria:orb?.querySelector('.hud-profile-trace path')?.getAttribute('d')===path,
   caminhos_configurados:spheres.every(x=>!!x.style.offsetPath)&&spheres.length===3,
   movimento_reduzido:matchMedia('(prefers-reduced-motion: reduce)').matches},
  fonte:{catalogo:'orb-perfis · 51 perfis; 52º não confirmado',motor:'ZPR v18 + esqueleto ∆7'},
  estado:'OBSERVADO_LOCALMENTE'};
}