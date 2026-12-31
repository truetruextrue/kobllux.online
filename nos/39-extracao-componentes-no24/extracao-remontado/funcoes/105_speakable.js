function speakable(text,max=220){
  let s=String(text).replace(/[#*_\x60]/g,'').normalize('NFKC').replace(/\s+/g,' ').trim(),out=[];
  while(s.length>max){let at=s.lastIndexOf(' ',max);if(at<=0)at=max;out.push(s.slice(0,at));s=s.slice(at).trim()}if(s)out.push(s);return out;
}