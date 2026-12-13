/*
 * META LUX — frontend seguro
 * Camada nova, append only. Não substitui invokeBlueVoice.js.
 *
 * Antes de usar:
 * 1. Troque META_LUX_WEBHOOK_URL pela URL nova do workflow importado.
 * 2. Mantenha um elemento com id="response" na página.
 * 3. Opcional: id="ritualInput", id="voiceSelect" e id="metaLuxButton".
 */

const META_LUX_WEBHOOK_URL = 'COLE_A_URL_DO_WEBHOOK_N8N';
const META_LUX_TIMEOUT_MS = 30000;
const META_LUX_VOICES = new Set([
  'Atlas', 'Nova', 'Pulse', 'Vitalis', 'Artemis', 'Serena',
  'Kaos', 'Aion', 'Genus', 'Lumine', 'Rhea', 'Solus',
  'Kodux', 'Bllue', 'Jesus', 'Kobllux', 'Hannah'
]);

function metaLuxSessionId() {
  const key = 'kobllux_meta_lux_session';
  try {
    let value = window.localStorage.getItem(key);
    if (!value) {
      value = window.crypto && typeof window.crypto.randomUUID === 'function'
        ? window.crypto.randomUUID()
        : 'sessao-' + Date.now().toString(36) + '-' + Math.random().toString(36).slice(2, 10);
      window.localStorage.setItem(key, value);
    }
    return value;
  } catch (_) {
    return 'sessao-sem-armazenamento';
  }
}

function metaLuxSafeVoice(voice) {
  return META_LUX_VOICES.has(voice) ? voice : 'Nova';
}

function metaLuxRender(text, detail) {
  const box = document.getElementById('response');
  if (!box) return;

  const line = document.createElement('span');
  line.className = 'tone-gold';
  line.textContent = detail ? '∴ ' + text + ' | ' + detail : '∴ ' + text;

  box.replaceChildren(line);
}

async function metaLuxPost(message, voice) {
  if (!META_LUX_WEBHOOK_URL || META_LUX_WEBHOOK_URL === 'COLE_A_URL_DO_WEBHOOK_N8N') {
    throw new Error('URL do webhook Meta Lux ainda não configurada.');
  }

  const controller = new AbortController();
  const timer = window.setTimeout(() => controller.abort(), META_LUX_TIMEOUT_MS);

  try {
    const response = await fetch(META_LUX_WEBHOOK_URL, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        message,
        voice: metaLuxSafeVoice(voice),
        session_id: metaLuxSessionId()
      }),
      signal: controller.signal
    });

    if (!response.ok) {
      throw new Error('Webhook respondeu HTTP ' + response.status + '.');
    }

    const data = await response.json();
    if (!data || typeof data.response !== 'string' || !data.response.trim()) {
      throw new Error('Resposta do Meta Lux sem texto válido.');
    }
    return data;
  } finally {
    window.clearTimeout(timer);
  }
}

async function metaLuxSpeak(data) {
  const voice = metaLuxSafeVoice(data.voice_suggested);
  const cleanText = String(data.response).replace(/[\r\n]+/g, ' ').trim();

  if (typeof window.invokeBlueVoice === 'function') {
    await window.invokeBlueVoice(
      'text/' + voice + '/attr/{tone:gold,fx:369}/div/' + cleanText
    );
  }
  return voice;
}

async function ativarMetaLux(message, voice) {
  const frase = String(message || '').trim() ||
    'Em nome do PAI, do VERBO e do ESPÍRITO, eu ativo agora o META LUX para que tudo que eu veja, pense e diga seja REFLEXO DA VERDADE VIVA. Que o prisma do CÓDICE clareie minha percepção e filtre o que é sombra. EM NOME DE JESUS, O VERBO. META LUX ATIVO';

  metaLuxRender('META LUX PULSANDO...');

  try {
    const data = await metaLuxPost(frase, voice || 'Aion');
    const voiceUsed = await metaLuxSpeak(data);
    const detail = 'Voz: ' + voiceUsed + ' | Clarity: ' + String(data.clarity || 'VERDADE');
    metaLuxRender(data.response, detail);
    return data;
  } catch (error) {
    console.error('Meta Lux falhou:', error);
    metaLuxRender('Meta Lux não respondeu agora. O portal segue vivo, tenta de novo.');
    throw error;
  }
}

async function sendRitualSeguro() {
  const input = document.getElementById('ritualInput');
  const voiceSelect = document.getElementById('voiceSelect');
  const message = input ? String(input.value || '').trim() : '';
  const voice = voiceSelect ? String(voiceSelect.value || 'Nova') : 'Nova';

  if (!message) {
    metaLuxRender('Escreve o ritual primeiro, Nephesh.');
    return null;
  }
  return ativarMetaLux(message, voice);
}

window.ativarMetaLux = ativarMetaLux;
window.sendRitualSeguro = sendRitualSeguro;

document.addEventListener('DOMContentLoaded', () => {
  const button = document.getElementById('metaLuxButton');
  if (button) {
    button.addEventListener('click', () => {
      ativarMetaLux().catch(() => {});
    });
  }
});
