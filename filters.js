(() => {
  'use strict';
  const controls = document.querySelector('.filters');
  const query = document.getElementById('company-search');
  const location = document.getElementById('location-filter');
  const cards = [...document.querySelectorAll('.company')];
  const buttons = [...document.querySelectorAll('[data-filter]')];
  const count = document.getElementById('results-count');
  const empty = document.getElementById('empty');
  let current = 'all';
  function update() {
    const term = query.value.trim().toLocaleLowerCase();
    const place = location.value;
    let shown = 0;
    cards.forEach(card => {
      const match = (!term || card.dataset.name.toLocaleLowerCase().includes(term))
        && (!place || card.dataset.location === place)
        && (current === 'all' || (current === 'hybrid' && card.dataset.hybrid === 'true') || (current === 'hiring' && card.dataset.hiring === 'true'));
      card.hidden = !match;
      if (match) shown++;
    });
    count.textContent = shown === cards.length ? `${cards.length} companies · Chennai, India` : `${shown} of ${cards.length} companies`;
    empty.hidden = shown !== 0;
    buttons.forEach(b => b.setAttribute('aria-pressed', String(b.dataset.filter === current)));
  }
  buttons.forEach(button => button.addEventListener('click', () => { current = button.dataset.filter; update(); }));
  query.addEventListener('input', update);
  location.addEventListener('change', update);
  document.getElementById('reset-filters').addEventListener('click', () => { current = 'all'; query.value = ''; location.value = ''; update(); query.focus(); });
  controls.hidden = false;
  update();
})();
