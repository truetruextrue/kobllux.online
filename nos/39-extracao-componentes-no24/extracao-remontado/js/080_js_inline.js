
/* append only: áudios em .b64.NN no repo, player junta e decodifica */
(function(){
document.addEventListener('play',function(e){var a=e.target;
 if(a.dataset.b64done||!a.src.includes('capitulos_audio/'))return;
 a.dataset.b64done='1';a.pause();var base=a.src+'.b64.',parts=[],n=1;
 function next(){fetch(base+String(n).padStart(2,'0')).then(function(r){
   if(!r.ok)throw 0;return r.text()}).then(function(t){parts.push(t);n++;next()})
  .catch(function(){if(!parts.length)return;
   var bin=atob(parts.join('').replace(/\s/g,''));var bytes=new Uint8Array(bin.length);
   for(var i=0;i<bin.length;i++)bytes[i]=bin.charCodeAt(i);
   a.src=URL.createObjectURL(new Blob([bytes],{type:'audio/mpeg'}));a.play();});}
 next();
},true);})();
