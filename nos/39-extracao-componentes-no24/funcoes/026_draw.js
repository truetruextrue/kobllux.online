function draw(s){
 const {n,phase}=s.geometria;let path='';
 for(let i=0;i<=360;i++){const t=i*Math.PI/180,rad=43*Math.cos(n*t),x=50+rad*Math.cos(t+phase),y=50+rad*Math.sin(t+phase);path+=(i?'L':'M')+x.toFixed(2)+' '+y.toFixed(2)+' ';}
 $('orb-geo-path').setAttribute('d',path);
}