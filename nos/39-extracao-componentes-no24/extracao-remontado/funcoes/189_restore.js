function restore(){
 if(visual){const {orb,path,d,stroke,dots}=visual;
  if(orb.isConnected){path.style.removeProperty('--d7-voice-trace');path.setAttribute('d',d);if(stroke===null)path.removeAttribute('stroke');else path.setAttribute('stroke',stroke);for(const {e,style} of dots)e.setAttribute('style',style);}
  visual=null;
 }
 root.removeAttribute('data-d7-voice-orb');
}