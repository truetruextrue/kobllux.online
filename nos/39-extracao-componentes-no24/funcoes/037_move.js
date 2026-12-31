function move(e){if(!gesture||gesture.id!==e.pointerId)return;const dy=e.clientY-gesture.start;if(Math.abs(dy)<8)return;e.preventDefault();gesture.moved=true;
 if(!gesture.closing&&dy>0){show('top',false);top.classList.add('dragging');const h=top.getBoundingClientRect().height;top.style.transform='translate(-50%,'+Math.min(0,dy-h)+'px)'}
 else if(gesture.closing&&dy<0){top.classList.add('dragging');top.style.transform='translate(-50%,'+dy+'px)'}
}