const set = (state, detail='') => {
            this.state.captureState=state;
            this.state.isListening=['starting','listening','stopping'].includes(state);
            btn.classList.toggle('listening',state==='listening');
            btn.setAttribute('aria-pressed',String(this.state.isListening));
            btn.title='Microfone · '+state+(detail?' · '+detail:'');
            document.dispatchEvent(new CustomEvent('kobllux:mic:state',{detail:{state,detail}}));
            window.KOB_D7_TOAST?.(btn.title);
        }