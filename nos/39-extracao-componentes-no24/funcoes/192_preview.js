function preview(kind,d){
 if(kind==='start'){playing=d.profile;draw(playing)}
 if(kind==='pause'){root.dataset.d7VoiceOrb='paused'}
 if(kind==='resume'&&playing){root.dataset.d7VoiceOrb='playing'}
 if(['end','error','retry','finish'].includes(kind))clear();
}