function hard(s){                       /* último recurso: por palavra; palavra gigante (URL) é fatiada */
      var cur = '', ws = s.split(' ');
      for (var i = 0; i < ws.length; i++){
        var w = ws[i];
        if (w.length > max){
          if (cur){ atoms.push(cur); cur = ''; }
          for (var k = 0; k < w.length; k += max) atoms.push(w.slice(k, k + max));
          continue;
        }
        if ((cur ? cur.length + 1 : 0) + w.length > max){ atoms.push(cur); cur = w; }
        else cur = cur ? cur + ' ' + w : w;
      }
      if (cur) atoms.push(cur);
    }