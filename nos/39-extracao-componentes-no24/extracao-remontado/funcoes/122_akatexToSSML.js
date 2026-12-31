function akatexToSSML(ritual){
 var p=parseAKaTeX(ritual);
 var tone=TONES[p.attrs.tone]||TONES.blue;
 var fx=p.attrs.fx==='369';
 var hz=HZ[norm(p.archetype)]||528;
 var brk=fx?'<break time="369ms"/> ':'';
 return {ssml:'<speak version="1.0" xml:lang="pt-BR"><voice name="'+norm(p.archetype)+'">'
  +'<prosody rate="'+Math.round(tone.rate*100)+'%" pitch="'+(fx?'+10%':'+0%')+'">'
  +brk+esc(p.text)+brk+'</prosody></voice></speak>',
  parsed:p,hz:hz,tone:p.attrs.tone,fx:fx};}