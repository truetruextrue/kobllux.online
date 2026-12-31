function next(){fetch(base+String(n).padStart(2,'0')).then(function(r){
   if(!r.ok)throw 0;return r.text()}).then(function(t){parts.push(t);n++;next()})
  .catch(function(){if(!parts.length)return;
   var bin=atob(parts.join('').replace(/\s/g,''));var bytes=new Uint8Array(bin.length);
   for(var i=0;i<bin.length;i++)bytes[i]=bin.charCodeAt(i);
   a.src=URL.createObjectURL(new Blob([bytes],{type:'audio/mpeg'}));a.play();});}