(() => {
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const calm = matchMedia('(prefers-reduced-motion: reduce)');
  const arrive = (items, from = 'translateY(14px)') => {
    if (calm.matches) return;
    items.slice(0, 12).forEach((el, i) => el.animate(
      [{ opacity: 0, transform: from }, { opacity: 1, transform: 'none' }],
      { duration: 320, delay: i * 35, easing: 'cubic-bezier(.2,.7,.2,1)', fill: 'backwards' }));
  };
  const money = n => '$' + n.toFixed(2).replace(/\B(?=(\d{3})+(?!\d))/g, ',');
  const DAYS = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
  const clock = m => {
    const h = Math.floor(m / 60), mm = m % 60, h12 = ((h + 11) % 12) + 1;
    return h12 + (mm ? ':' + String(mm).padStart(2, '0') : '') + (h < 12 ? 'am' : 'pm');
  };

  // Time now in Houston, plus the calendar date so holidays can be skipped.
  const houston = () => {
    const p = Object.fromEntries(new Intl.DateTimeFormat('en-US', {
      timeZone: 'America/Chicago', year: 'numeric', month: 'numeric', day: 'numeric',
      hour: '2-digit', minute: '2-digit', hourCycle: 'h23'
    }).formatToParts(new Date()).map(x => [x.type, x.value]));
    const date = new Date(Date.UTC(+p.year, +p.month - 1, +p.day));
    return { date, day: date.getUTCDay(), now: +p.hour * 60 + +p.minute };
  };
  const addDays = (date, n) => new Date(date.getTime() + n * 864e5);
  // US holidays the lunch special skips ("holidays excluded" on the restaurant's menu).
  const nth = (y, m, wd, n) => { // n-th weekday of a month; n = -1 for the last one
    if (n > 0) { const first = new Date(Date.UTC(y, m, 1)).getUTCDay(); return 1 + ((wd - first + 7) % 7) + (n - 1) * 7; }
    const last = new Date(Date.UTC(y, m + 1, 0)); return last.getUTCDate() - ((last.getUTCDay() - wd + 7) % 7);
  };
  const holiday = date => {
    const y = date.getUTCFullYear(), m = date.getUTCMonth(), d = date.getUTCDate();
    const list = [[0, 1, "New Year's Day"], [4, nth(y, 4, 1, -1), 'Memorial Day'], [6, 4, 'the Fourth of July'],
      [8, nth(y, 8, 1, 1), 'Labor Day'], [10, nth(y, 10, 4, 4), 'Thanksgiving'],
      [11, 25, 'Christmas Day']];
    const hit = list.find(([hm, hd]) => hm === m && hd === d);
    return hit ? hit[2] : null;
  };
  // Opening hours and lunch special, in minutes after midnight. Edit here if the hours change.
  const OPEN = d => (d === 0 || d === 6) ? [720, 1260] : [660, 1260];
  const LUNCH = d => d === 0 ? null : d === 6 ? [690, 870] : [660, 870];
  const lunchOn = date => holiday(date) ? null : LUNCH(date.getUTCDay());
  const dayName = (date, today) => {
    const diff = Math.round((date - today) / 864e5);
    if (diff === 1) return 'tomorrow';
    const name = DAYS[date.getUTCDay()];
    return diff < 7 ? name : name + ', ' + date.toLocaleDateString('en-US', { month: 'long', day: 'numeric', timeZone: 'UTC' });
  };

  const status = () => {
    const { date, day, now } = houston();
    const [o, c] = OPEN(day);
    const open = now >= o && now < c;
    const el = $('#openNow');
    const hol = holiday(date);
    if (hol) {
      el.textContent = `It's ${hol}, so hours may differ. Please call to check.`;
      el.classList.remove('is-open');
    } else {
      const tmr = addDays(date, 1), tHol = holiday(tmr);
      el.textContent = open ? `Open now until ${clock(c)}`
        : now < o ? `Closed now. Opens today at ${clock(o)}`
        : tHol ? `Closed now. Tomorrow is ${tHol}, so please call to check hours.`
        : `Closed now. Opens tomorrow at ${clock(OPEN((day + 1) % 7)[0])}`;
      el.classList.toggle('is-open', open);
    }
    $$('.hours tr').forEach(tr => tr.classList.toggle('today', tr.dataset.d.split(' ').includes(String(day))));

    // The lunch clock: how long the $10.95 lunch has left, or when it comes back. Skips holidays.
    const line = $('#lunchLine'), fill = $('#lunchFill');
    const l = lunchOn(date);
    const usual = 'Monday to Friday 11am to 2:30pm, Saturday 11:30am to 2:30pm. Not on holidays.';
    if (l && now >= l[0] && now < l[1]) {
      const left = l[1] - now, h = Math.floor(left / 60), m = left % 60;
      line.innerHTML = `<span class="big">Lunch special is on now</span>${h ? h + ' hr ' : ''}${m} min left, until ${clock(l[1])}`;
      fill.style.width = ((now - l[0]) / (l[1] - l[0]) * 100) + '%';
    } else {
      if (l && now < l[0]) {
        line.innerHTML = `<span class="big">Lunch special starts at ${clock(l[0])}</span>Today, ${DAYS[day]}, until ${clock(l[1])}`;
      } else {
        let d = date, nl = null;
        for (let i = 1; i <= 14 && !nl; i++) { d = addDays(date, i); nl = lunchOn(d); }
        const why = hol ? `No lunch special today for ${hol}. ` : '';
        line.innerHTML = `<span class="big">Lunch special is back ${dayName(d, date)} at ${clock(nl[0])}</span>${why}${usual}`;
      }
      fill.style.width = '0';
    }
  };
  status();
  setInterval(status, 60000);

  // Menu: one section at a time on wide screens, every match while searching.
  const cats = $$('.cat'), tabs = $$('#tabs button'), q = $('#q'), count = $('#count'), next = $('#nextCat');
  let current = cats[0].id;
  const render = () => {
    const term = q.value.trim().toLowerCase();
    let shown = 0;
    cats.forEach(cat => {
      let any = false;
      $$('li', cat).forEach(li => {
        const hit = !term || li.textContent.toLowerCase().includes(term);
        li.hidden = !hit;
        if (hit) { any = true; shown++; }
      });
      cat.hidden = term ? !any : cat.id !== current;
    });
    tabs.forEach(t => t.setAttribute('aria-pressed', String(!term && t.dataset.cat === current)));
    count.textContent = term ? (shown ? `${shown} ${shown === 1 ? 'dish' : 'dishes'} match “${q.value.trim()}”` : 'No dishes match. Try another word.') : '';
    const i = cats.findIndex(c => c.id === current);
    next.hidden = !!term || i === cats.length - 1;
    if (!next.hidden) next.textContent = 'Next: ' + $('h3', cats[i + 1]).textContent;
  };
  const show = id => { current = id; q.value = ''; render(); arrive($$(`#${id} li`)); };
  tabs.forEach(t => t.addEventListener('click', () => { show(t.dataset.cat); $('#menu').scrollIntoView({ block: 'start' }); }));
  next.addEventListener('click', () => { const i = cats.findIndex(c => c.id === current); show(cats[i + 1].id); $('#menu').scrollIntoView({ block: 'start' }); });
  q.addEventListener('input', render);
  render();

  // Photo cards jump to the dish in the menu and open its section.
  $$('.cards a').forEach(a => a.addEventListener('click', ev => {
    const li = document.getElementById(a.dataset.dish);
    if (!li) return;
    ev.preventDefault();
    show(li.closest('.cat').id);
    li.scrollIntoView({ block: 'center', behavior: calm.matches ? 'auto' : 'smooth' });
    if (!calm.matches) li.animate([{ background: '#fde9c4' }, { background: 'transparent' }], { duration: 1800 });
  }));

  // Catering tray builder. Nothing is sent or stored: it writes an email the visitor sends.
  const trays = $$('#trays dl > div').map(row => {
    const dt = $('dt', row), name = dt.firstChild.textContent.trim(), price = +$('dd', row).dataset.price;
    const step = document.createElement('div');
    step.className = 'step';
    step.innerHTML = '<button type="button">−</button><output>0</output><button type="button">+</button>';
    row.append(step);
    const [less, more] = $$('button', step);
    less.setAttribute('aria-label', 'Remove one ' + name);
    more.setAttribute('aria-label', 'Add one ' + name);
    const tray = { name, price, qty: 0, row, out: $('output', step) };
    less.addEventListener('click', () => { tray.qty = Math.max(0, tray.qty - 1); update(); });
    more.addEventListener('click', () => { tray.qty++; update(); });
    return tray;
  });
  let people = 0;
  const total = () => trays.reduce((s, t) => s + t.qty * t.price, 0);
  const orderText = sum => ['Hello, I would like to ask about a catering order.', '',
    people ? `For about ${people} people.` : '', 'Date and time: ', 'Pickup or delivery: ', '',
    ...trays.filter(t => t.qty).map(t => `${t.qty} x ${t.name} (${money(t.qty * t.price)})`), '',
    'Food total: ' + money(sum) + ', before tax and delivery.', 'Please confirm the order, how many each tray serves, and the final price.'
  ].filter((l, i, a) => l !== '' || a[i - 1] !== '').join('\n');
  let shownTotal = 0;
  const update = () => {
    const sum = total(), n = trays.reduce((c, t) => c + t.qty, 0);
    trays.forEach(t => { t.out.textContent = t.qty; t.row.classList.toggle('picked', t.qty > 0); });
    $('#order').hidden = !n;
    $('#orderCount').textContent = `${n} ${n === 1 ? 'item' : 'items'}` + (people ? `, about ${money(sum / people)} a person` : '');
    $('#orderEmail').href = 'mailto:Morningsidethai.tx@gmail.com?subject=' + encodeURIComponent('Catering order request') +
      '&body=' + encodeURIComponent(orderText(sum));
    // The total counts up to its new value.
    const from = shownTotal, start = performance.now();
    shownTotal = sum;
    const tick = t => {
      const k = calm.matches ? 1 : Math.min(1, (t - start) / 450);
      $('#orderTotal').textContent = money(from + (sum - from) * (1 - Math.pow(1 - k, 3)));
      if (k < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  };
  const form = $('#guestForm');
  form.hidden = false;
  form.addEventListener('submit', ev => {
    ev.preventDefault();
    people = Math.max(5, Math.min(200, Math.round(+$('#guests').value) || 20));
    const set = (name, qty) => { trays.find(t => t.name === name).qty += qty; };
    trays.forEach(t => t.qty = 0);
    const mains = ['Noodle Tray', 'Curry Tray', 'Chicken Entree Tray', 'Fried Rice Tray'];
    for (let i = 0; i < Math.ceil(people / 8); i++) set(mains[i % mains.length], 1);
    set('Crispy Veggie Rolls', Math.ceil(people / 12));
    set('Jasmine Rice Tray', Math.ceil(people / 16));
    set('Thai Tea', Math.ceil(people / 10));
    update();
    arrive($$('#trays .picked'), 'translateX(-18px)');
  });
  $('#orderCopy').addEventListener('click', async ev => {
    const b = ev.currentTarget;
    try { await navigator.clipboard.writeText(orderText(total())); b.textContent = 'Copied'; }
    catch { b.textContent = 'Copy failed'; }
    setTimeout(() => { b.textContent = 'Copy'; }, 1800);
  });
  $('#orderClear').addEventListener('click', () => { people = 0; trays.forEach(t => t.qty = 0); update(); });
})();
