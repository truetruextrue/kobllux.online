/* ∆7 · Espelho de geometria. Não possui catálogo, gerador ou storage próprio. */
(()=>{'use strict';
const root=document.documentElement, source=document.getElementById('orb-geo');
const targets=['mainCard','hudControlPanel','hudSidePanel','hudPullHandle','hudMenuBtn','hudPanelGrip','orb-component-controls'].map(id=>document.getElementById(id));
const mirrors=['hudControlPanel','hudSidePanel'].map(id=>{
  const header=document.getElementById(id).querySelector('header');
  const svg=source.cloneNode(true);
  svg.removeAttribute('id');svg.removeAttribute('role');svg.removeAttribute('aria-label');svg.setAttribute('aria-hidden','true');
  svg.setAttribute('class','hud-orb-geometry');
  svg.querySelectorAll('[id]').forEach(el=>el.removeAttribute('id'));
  const center=document.createElementNS('http://www.w3.org/2000/svg','circle');
  center.setAttribute('cx','50');center.setAttribute('cy','50');center.setAttribute('r','2.5');center.setAttribute('class','hud-orb-center');
  svg.append(center);header.prepend(svg);return svg;
});
function inherit(){
 const s=window.KOBLLUX_PROFILE_SKELETON.current();
 const d=source.querySelector('path').getAttribute('d');
 mirrors.forEach(m=>m.querySelector('path').setAttribute('d',d));
 targets.forEach(el=>{
   el.dataset.orbSeed=String(s.seed);el.dataset.orbProfile=s.selected||'IDENTIDADE';
   el.dataset.orbGeometry=String(s.geometria.n);el.dataset.orbPhase=String(s.geometria.phase);
 });
}
document.addEventListener('kobllux:profile:resolved',inherit);inherit();
})();
