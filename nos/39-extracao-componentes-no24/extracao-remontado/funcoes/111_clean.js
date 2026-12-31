function clean(raw){if(!window.DOMPurify)return esc(raw).replace(/\n/g,'<br>');let source;
 if(fullHTML(raw)){const doc=new DOMParser().parseFromString(raw,'text/html');source=(doc.querySelector('main')||doc.body).innerHTML}
 else if(window.marked)source=marked.parse(raw);else return esc(raw).replace(/\n/g,'<br>');
 return DOMPurify.sanitize(source,SAFE)
}