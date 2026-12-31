function updateMode(){const hud=isHeader();document.body.classList.toggle('hud-panel-mode',hud);
 if(hud&&controls.parentNode!==slot)slot.appendChild(controls);
 if(!hud&&controls.parentNode===slot){originalParent.insertBefore(controls,next?.parentNode===originalParent?next:null);close(false)}
}