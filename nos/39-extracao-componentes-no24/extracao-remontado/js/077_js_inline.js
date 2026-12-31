/* Proposta de leitura LaTeX/KaTeX; não presume significado de Alcatex/Elatex. */
(function(root,factory){const api=factory();if(typeof module==='object'&&module.exports)module.exports=api;else root.KOB_D7_MATH_SPEECH=api})(globalThis,()=>{
'use strict';
const words={times:'vezes',cdot:'vezes',div:'dividido por',infty:'infinito',Delta:'delta',delta:'delta',pi:'pi',theta:'teta',phi:'fi',varphi:'fi',omega:'ômega',Omega:'ômega',sin:'seno de',cos:'cosseno de',tan:'tangente de',leq:'menor ou igual a',geq:'maior ou igual a',neq:'diferente de',to:'vai para',longrightarrow:'vai para',approx:'aproximadamente',sum:'somatório',pm:'mais ou menos',alpha:'alfa',beta:'beta',lambda:'lambda',log:'logaritmo',exp:'exponencial de',left:'',right:'',quad:'',qquad:''};
function formula(input){const s=String(input),unknown=new Set();let i=0;
 function scan(end=null,depth=0){if(depth>32)throw Error('nível de grupos excedido');const out=[];
 while(i<s.length){let c=s[i++];if(c===end)return out.join(' ');if(c==='{'){out.push(scan('}',depth+1));continue}if(c==='}'){unknown.add('grupo-de-fechamento');out.push(c);continue}
 if(c==='\\'){const m=s.slice(i).match(/^[A-Za-z]+/);if(!m){if(i<s.length)out.push(s[i++]);continue}const k=m[0];i+=k.length;
 if(k==='frac'){const x=arg(depth),y=arg(depth);out.push('fração, numerador '+x+', denominador '+y+', fim da fração');}
 else if(k==='sqrt'){out.push('raiz quadrada de '+arg(depth)+', fim da raiz');}
 else if(['mathrm','mathbf','text','operatorname','mathcal','mathbb','mathit','boldsymbol'].includes(k))out.push(arg(depth));
 else if(k==='color'){arg(depth);out.push(arg(depth))}
 else if(Object.hasOwn(words,k))out.push(words[k]);else{unknown.add(k);out.push('comando '+k)}
 continue}
 if(c==='^'||c==='_'){out.push((c==='^'?'elevado a ':'índice ')+arg(depth));continue}
 if(c==='=')out.push('igual a');else if(c==='×')out.push('vezes');else if(c==='÷'||c==='/')out.push('dividido por');else if(c==='∞')out.push('infinito');else if(c==='Δ'||c==='∆')out.push('delta');else if(c==='+'||c==='-')out.push(c==='+'?'mais':'menos');else if(/[\p{L}\p{N}.]/u.test(c)){const m=s.slice(i).match(/^[\p{L}\p{N}.]*/u)[0];i+=m.length;out.push(c+m)}else out.push(c);
 }if(end)unknown.add('grupo-aberto');return out.join(' ');}
 function arg(depth){while(/\s/.test(s[i]||'')&&i<s.length)i++;if(s[i]==='{'){i++;return scan('}',depth+1)}if(s[i]==='\\'){const m=s.slice(i+1).match(/^[A-Za-z]+/);if(m){i+=1+m[0].length;return words[m[0]]??('comando '+m[0])}}return s[i++]??''}
 // keep words and digit groups intact in the literal stream: tokenize chunks rather than individual letters.
 try{const text=scan().replace(/\s+/g,' ').trim();return {text,unknown:[...unknown]}}catch(e){return {text:s,unknown:[e.message]}}
}
return Object.freeze({formula});
});
