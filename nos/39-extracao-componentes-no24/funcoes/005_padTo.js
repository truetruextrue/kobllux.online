function padTo(text, size) {
    text = String(text);
    if (text.length >= size) return text.slice(0, size);
    return text + ' '.repeat(size - text.length);
  }