function sync(){
 const s=window.KOBLLUX_PROFILE_SKELETON.current(),st=window.KOBLLUX_ORB_STATE.current();
 geoSVG.querySelector('path').setAttribute('d',get('orb-geo-path').getAttribute('d'));
 detail(hudState,[['Modo',st.ui.modo],['Perfil',st.perfil],['Tema',st.ui.tema],['Opcode',st.zpr?.opcode||'não confirmado'],['Painel',st.ui.painel]]);
 detail(geoData,[['Perfil',s.selected||'IDENTIDADE'],['n',s.geometria.n],['Fase (rad)',s.geometria.phase],['Símbolo',s.geometria.simbolo||'não confirmado'],['LaTeX',s.geometria.latex||'não confirmado'],['Origem','catálogo visual / geometria proposta']]);
 detail(motionData,[['Camadas ZPR',st.orb.camadas],['Esferas',st.orb.esferas],['Mesma curva',st.orb.mesma_geometria?'sim':'não'],['Caminhos configurados',st.orb.caminhos_configurados?'sim':'não'],['Movimento reduzido',st.orb.movimento_reduzido?'sim':'não'],['Medição real','Página 3 · Workflow']]);
}