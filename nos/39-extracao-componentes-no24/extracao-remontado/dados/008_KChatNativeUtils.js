const KChatNativeUtils = {
    copy(btn) { const b = btn.closest('.msg-block'); if(!b)return; navigator.clipboard.writeText(b.innerText.replace("content_copy","").trim()).then(()=>KChatNativeApp.showToast("Copiado")).catch(()=>KChatNativeApp.showToast("Falha ao copiar",true)); },
    speak(btn) { const b=btn.closest('.msg-block');if(b)window.KOBLLUX_NEBULA_LIBRARIAN?.speak(b.dataset.raw||b.innerText); },
    edit(btn) { const b = btn.closest('.msg-block'); const t = b.innerText.replace("content_copy","").trim(); document.getElementById('userInput').value = t; b.remove(); KChatNativeApp.speakText("Editando"); }
}