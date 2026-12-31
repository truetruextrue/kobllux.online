function next(){if(i>=window.KOBLLUX_ORACULO_WORD.length)return;var cap=window.KOBLLUX_ORACULO_WORD[i++];
  window.KChatNativeApp.addMessage('ai',cap.source);
  var blocks=document.querySelectorAll('#chat-container .msg-block.ai');var block=blocks[blocks.length-1];
  if(block){var audio=document.createElement('audio');audio.controls=true;audio.preload='none';audio.style.width='100%';audio.src='capitulos_audio/'+cap.audio;block.insertBefore(audio,block.firstChild);}
  setTimeout(next,400);}