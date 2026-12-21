(() => {
  let saved;
  try { saved = localStorage.getItem('prg-theme'); } catch {}
  const prefersDark = matchMedia('(prefers-color-scheme: dark)').matches;
  document.documentElement.dataset.theme =
    saved === 'limestone' || saved === 'black' ? saved : prefersDark ? 'black' : 'limestone';
})();
