function bllue_voice_for(archName, text){
  const cfg = bllue_voices[archName] || bllue_voices.JESUS;
  const u = new SpeechSynthesisUtterance(text);
  u.lang = cfg.lang; u.rate = cfg.rate; u.pitch = cfg.pitch;
  const v = rhea_find_voice(cfg);
  if (v){ u.voice = v; u.lang = v.lang || cfg.lang; }
  return u;
}