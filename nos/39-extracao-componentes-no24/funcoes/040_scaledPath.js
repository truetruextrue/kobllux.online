function scaledPath(d,size){
 return d.replace(/([ML])\s*(-?\d+(?:\.\d+)?)\s+(-?\d+(?:\.\d+)?)/g,
 (_,cmd,x,y)=>cmd+(Number(x)*size/100).toFixed(3)+' '+(Number(y)*size/100).toFixed(3));
}