function fusionNativeIcon(name, size = 24) {
  const original = String(name || '').trim().toLowerCase();
  const resolved = Object.prototype.hasOwnProperty.call(FUSION_ICON_ALIASES, original)
    ? FUSION_ICON_ALIASES[original]
    : original;
  const found = Object.prototype.hasOwnProperty.call(FUSION_ICONS, resolved);
  const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');

  if (!found && !fusionMissingIcons.has(original)) {
    fusionMissingIcons.add(original);
    console.warn('[Fusion Icons] Ícone não cadastrado:', original);
  }

  svg.setAttribute('width', String(size));
  svg.setAttribute('height', String(size));
  svg.setAttribute('viewBox', '0 0 24 24');
  svg.setAttribute('fill', 'none');
  svg.setAttribute('stroke', 'currentColor');
  svg.setAttribute('stroke-width', '2');
  svg.setAttribute('stroke-linecap', 'round');
  svg.setAttribute('stroke-linejoin', 'round');
  svg.setAttribute('aria-hidden', 'true');
  svg.setAttribute('focusable', 'false');
  // Classes legadas mantidas apenas para compatibilidade com o CSS existente.
  svg.setAttribute('class', 'native-icon lucide');
  if (/^[a-z0-9-]+$/.test(original)) svg.classList.add('lucide-' + original);
  svg.setAttribute('data-kodux-icon', original);
  svg.innerHTML = found ? FUSION_ICONS[resolved] : FUSION_ICONS['help-circle'];
  return svg;
}