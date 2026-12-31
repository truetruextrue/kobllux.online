function inherit(){
 const s=window.KOBLLUX_PROFILE_SKELETON.current();
 const d=source.querySelector('path').getAttribute('d');
 mirrors.forEach(m=>m.querySelector('path').setAttribute('d',d));
 targets.forEach(el=>{
   el.dataset.orbSeed=String(s.seed);el.dataset.orbProfile=s.selected||'IDENTIDADE';
   el.dataset.orbGeometry=String(s.geometria.n);el.dataset.orbPhase=String(s.geometria.phase);
 });
}