// Both editions share these anchors even though the headings are translated.
(() => {
  const links = document.querySelectorAll('.mast .langs a');
  const sections = [...document.querySelectorAll('article h2 a[id], article h3 a[id]')];
  const mast = document.querySelector('.mast');
  function sync() {
    const line = mast.getBoundingClientRect().bottom + 42;
    const end = window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 2;
    const current = sections.findLast(section => end || section.getBoundingClientRect().top <= line);
    const id = current ? current.id : location.hash === '#contents' ? 'contents' : '';
    for (const link of links) {
      if (link.hash.slice(1) !== id) link.hash = id;
    }
  }
  for (const event of ['scroll', 'resize', 'pageshow', 'hashchange']) {
    window.addEventListener(event, sync, {passive: true});
  }
  sync();
})();
