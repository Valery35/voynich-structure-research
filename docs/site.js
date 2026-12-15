const search = document.querySelector('input[type=search]');
if (search) {
  const rows = [...document.querySelectorAll('.row')];
  function filter() {
    const term = search.value.toLowerCase().trim();
    let count = 0;
    for (const row of rows) {
      const match = /^\d+$/.test(term) ? Number(row.firstChild.textContent) === Number(term) : row.textContent.toLowerCase().includes(term);
      row.hidden = !match;
      count += Number(match);
    }
    document.querySelector('output').textContent = count + ' / ' + rows.length;
  }
  search.addEventListener('input', filter);
  filter();
}
const toggle = document.querySelector('#toggle');
if (toggle) {
  function countPairs() {
    document.querySelector('output').textContent = toggle.checked ? '82 / 107' : '82 / 82';
    document.querySelector('.meter').style.setProperty('--progress', toggle.checked ? '76.64%' : '100%');
  }
  toggle.addEventListener('change', countPairs);
  countPairs();
}

if (location.pathname.split('/').pop().startsWith('startup')) {
  function syncChapter() {
    document.querySelectorAll('.langs a').forEach(link => link.hash = location.hash);
  }
  window.addEventListener('hashchange', syncChapter);
  syncChapter();
}
