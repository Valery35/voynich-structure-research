(() => {
  const t = (en, ru) => document.documentElement.lang === 'ru' ? ru : en;
  const byId = id => document.getElementById(id);
  function panel(id, labels, update) {
    const box = byId(id);
    const note = document.createElement('div');
    note.setAttribute('aria-live', 'polite');
    const buttons = labels.map((label, index) => {
      const button = document.createElement('button');
      button.textContent = label;
      button.onclick = () => {
        buttons.forEach((b, n) => b.setAttribute('aria-pressed', n === index));
        note.textContent = update(index);
      };
      return button;
    });
    box.append(...buttons, note);
    buttons[0].click();
  }
  const degrees = byId('degrees').nextElementSibling;
  panel('degrees', ['IT', 'ZL'], mode => {
    const values = [...degrees.tBodies[0].rows].map(row => {
      for (const i of [2, 3]) row.cells[i].classList.toggle('hit', i === mode + 2);
      return row.cells[mode + 2].textContent.trim().split(' ').pop();
    });
    return values.join(' · ') + t(' — line 12 gives ', ' — в строке 12 ') + values.at(-1);
  });
  const lines = [...byId('frame').nextElementSibling.tBodies[0].rows];
  panel('frame', [t('Matches','Совпадения'), t('Differences','Различия')], mode => {
    const hits = [];
    for (let i = 1; i < lines[0].cells.length; i++) {
      const same = lines[0].cells[i].textContent === lines[1].cells[i].textContent;
      const active = same === !mode;
      if (active) hits.push(i);
      lines.forEach(row => row.cells[i].classList.toggle('hit', active));
    }
    return t('Selected positions','Выделены позиции') + '  ·  ' + hits.join(', ');
  });
  const readings = byId('readings').nextElementSibling;
  panel('readings', [t('Both agree','Обе согласны'), 'IT', 'ZL'], mode => {
    const cols = mode ? [mode] : [1,2];
    let count = 0;
    for (const row of readings.tBodies[0].rows) {
      const matches = cols.every(i => row.cells[i].textContent === 'otaiin otain');
      if (matches) count++;
      for (const i of [1,2]) row.cells[i].classList.toggle('hit',matches && cols.includes(i));
    }
    return 'otaiin otain  ·  ' + count + ' / ' + readings.tBodies[0].rows.length;
  });
  const texts = [...byId('rows').nextElementSibling.querySelectorAll('code')].map(el =>
    [el, el.textContent.trim().split(/\s+/)]);
  panel('rows', [t('Full lines','Полные строки'), t('Filter','Отбор'), t('Indices','Индексы')], mode => {
    for (const [el, words] of texts) {
      el.replaceChildren();
      for (const word of words) {
        const match = word.match(/a(i{0,3})n$/);
        if (!match && mode) continue;
        const token = document.createElement(match ? 'mark' : 'span');
        token.textContent = mode === 2 ? match[1].length + 1 : word;
        el.append(token, ' ');
      }
    }
    return [t('The highlighted words will appear in the filtered view.','Выделены слова, которые останутся после отбора.'),
      t('The selected words appear in their original order with intervening words omitted.','Отобранные слова показаны в исходном порядке без промежуточных слов.'),
      'an → 1 · ain → 2 · aiin → 3 · aiiin → 4'][mode];
  });
  const scans = byId('scans');
  const records = [...scans.nextElementSibling.tBodies[0].rows];
  const zoom = document.createElement('a');
  const img = document.createElement('img');
  zoom.append(img);
  scans.append(zoom);
  panel('scans', records.map(r => r.cells[0].textContent), i => {
    const [address, start, pos] = [...records[i].cells].map(c => c.textContent);
    records.forEach((row,n) => row.classList.toggle('hit', n === i));
    img.alt = address + ' · ' + start + ' · Beinecke MS 408';
    img.src = zoom.href = ['15.jpg','112v20.jpg','27.jpg','115v18.jpg'][i];
    return address + ' · olkeedy ' + (Number(pos) ? t('at position ','на позиции ') + pos :
      t('absent','отсутствует')) + t(' · Open image to enlarge',' · Нажмите на снимок для увеличения');
  });
  function keepAnchor() {
    document.querySelectorAll('.langs a').forEach(a => a.hash = location.hash);
  }
  window.addEventListener('hashchange', keepAnchor);
  keepAnchor();
})();
