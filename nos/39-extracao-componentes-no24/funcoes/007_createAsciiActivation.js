function createAsciiActivation(name) {
    const clean = (name || '').trim() || 'Convidado';
    const displayName = `${clean}.Dual Infodose`;
    const title = 'CÉREBRO-ORÁCULO — BASE v1';
    const width = 35;
    const top = `+${'-'.repeat(width)}+`;
    const titleLine = `| ${padTo(title, width - 2)} |`;
    const nameLine = `Ativar: ${displayName}`;
    return {
      ascii: [top, titleLine, top, nameLine].join('\n'),
      displayName,
      root: root369(clean),
      title
    };
  }