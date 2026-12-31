function renderNativeIcons(root = document) {
  const selector = '[data-lucide], i[data-icon], span[data-icon], svg[data-icon]';
  const nodes = Array.from(root.querySelectorAll(selector));
  if (root.matches && root.matches(selector)) nodes.unshift(root);

  nodes.forEach(el => {
    const name = el.getAttribute('data-lucide') || el.getAttribute('data-icon');
    if (!name) return;
    const svg = fusionNativeIcon(name);

    // Preserva id, estilo, dimensões, classes e atributos ARIA do placeholder.
    Array.from(el.attributes).forEach(attr => {
      if (attr.name === 'class') {
        attr.value.split(/\s+/).filter(Boolean).forEach(cls => svg.classList.add(cls));
      } else if (!['data-lucide', 'data-icon', 'data-kodux-icon'].includes(attr.name)) {
        svg.setAttribute(attr.name, attr.value);
      }
    });

    if (svg.hasAttribute('aria-label') || svg.hasAttribute('aria-labelledby')) {
      if (!el.hasAttribute('aria-hidden')) svg.removeAttribute('aria-hidden');
      if (!svg.hasAttribute('role')) svg.setAttribute('role', 'img');
    }

    el.replaceWith(svg);
  });
}