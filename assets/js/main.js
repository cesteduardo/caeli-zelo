/* Caeli Zelo · main.js (base: Zelo) */
(() => {
  document.body.classList.remove('no-js');
  const doc = document.documentElement;
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const calmo = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const TX = window.CAELI || {};

  // chave claro/escuro
  const chave = $('[data-tema]');
  const pintarChave = () => {
    const escuro = doc.dataset.tema === 'escuro';
    chave.setAttribute('aria-checked', String(escuro));
    chave.setAttribute('aria-label', escuro ? chave.dataset.claro : chave.dataset.escuro);
  };
  pintarChave();
  chave.addEventListener('click', () => {
    const escuro = doc.dataset.tema !== 'escuro';
    if (escuro) doc.dataset.tema = 'escuro'; else delete doc.dataset.tema;
    try { localStorage.setItem('caeli-zelo-tema', escuro ? 'escuro' : 'claro'); } catch (_) { /* navegação privada */ }
    pintarChave();
  });

  // faixa de fotos: duplica para o loop contínuo
  const track = $('.mq__track');
  if (track) track.append(...[...track.children].map(n => n.cloneNode(true)));

  // ilha: vira vidro ao rolar
  const topbar = $('#topbar');
  const onScroll = () => topbar.classList.toggle('solid', scrollY > 60);
  addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // seção atual: acende no menu e dá nome à ilha (celular)
  const nowLabel = $('#nowLabel');
  const navLinks = $$('.nav a, .dlink');
  let atual = '';
  const setNow = (nome, id) => {
    navLinks.forEach(a => a.classList.toggle('on', a.getAttribute('href') === `#${id}`));
    if (nome === atual) return;
    atual = nome;
    nowLabel.classList.add('swap');
    setTimeout(() => { nowLabel.textContent = nome; nowLabel.classList.remove('swap'); }, 180);
  };
  const secIo = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) setNow(e.target.dataset.name, e.target.id);
  }), { rootMargin: '-45% 0px -50% 0px' });
  $$('[data-name]').forEach(sec => secIo.observe(sec));

  // menu do celular
  const menuBtn = $('#menuBtn');
  const setMenu = aberto => {
    document.body.classList.toggle('menu-open', aberto);
    menuBtn.setAttribute('aria-expanded', aberto);
    menuBtn.setAttribute('aria-label', aberto ? TX.menu_fechar : TX.menu_abrir);
  };
  menuBtn.addEventListener('click', () => setMenu(!document.body.classList.contains('menu-open')));
  $$('#drawer a').forEach(a => a.addEventListener('click', () => setMenu(false)));
  $('#scrim').addEventListener('click', () => setMenu(false));
  addEventListener('keydown', e => e.key === 'Escape' && setMenu(false));
  matchMedia('(min-width: 1181px)').addEventListener('change', e => e.matches && setMenu(false));

  // entrada: o que entra na tela junto aparece em cascata
  const io = new IntersectionObserver(es => {
    es.filter(e => e.isIntersecting).forEach((e, k) => {
      e.target.style.setProperty('--d', `${Math.min(k, 8) * 80}ms`);
      e.target.classList.add('is-in');
      io.unobserve(e.target);
    });
  }, { rootMargin: '0px 0px -8% 0px' });
  $$('.reveal').forEach(el => io.observe(el));

  // números do hero contam até o valor
  if (!calmo) {
    $$('.hero__facts b[data-conta]').forEach(b => {
      const fim = +b.dataset.conta, pre = b.dataset.pre || '', mil = b.dataset.mil || '';
      const fmt = v => pre + (fim >= 1000 ? String(v).replace(/\B(?=(\d{3})+(?!\d))/g, mil) : String(v).padStart(2, '0'));
      const t0 = performance.now(), dur = 1400;
      const passo = t => {
        const p = Math.min((t - t0) / dur, 1);
        b.textContent = fmt(Math.round(fim * (1 - (1 - p) ** 3)));
        if (p < 1) requestAnimationFrame(passo);
      };
      b.textContent = fmt(0);
      requestAnimationFrame(passo);
    });
  } else {
    $$('.hero__facts b[data-conta]').forEach(b => { if (+b.dataset.conta < 10) b.textContent = b.dataset.conta.padStart(2, '0'); });
  }

  // resultados: filtros, "ver todos" e carrossel no celular
  const btns = $$('.filters button');
  const itens = $$('.res');
  const count = $('#resCount');
  const mais = $('[data-mais]');
  const grade = $('.galeria__grade');
  let todos = false;
  const LIMITE = itens.filter(i => !i.hasAttribute('data-extra')).length;
  const filtrar = (f, inicial) => {
    btns.forEach(x => x.setAttribute('aria-pressed', x.dataset.f === f));
    const ativo = btns.find(x => x.dataset.f === f);
    const bar = ativo.parentElement;
    const ra = ativo.getBoundingClientRect(), rb = bar.getBoundingClientRect();
    if (!inicial) bar.scrollBy({ left: ra.left - rb.left - (rb.width - ra.width) / 2, behavior: calmo ? 'auto' : 'smooth' });
    let n = 0;
    itens.forEach(d => {
      const ok = f === 'all' || d.dataset.area === f;
      d.hidden = !ok;
      if (!ok) return;
      d.classList.toggle('oculto', !todos && n >= LIMITE);
      if (inicial) { n++; return; }
      io.unobserve(d);
      d.classList.remove('is-in');
      d.style.setProperty('--d', `${Math.min(n++, 8) * 60}ms`);
    });
    if (!inicial) { void document.body.offsetWidth; itens.forEach(d => d.hidden || d.classList.add('is-in')); }
    if (count) count.textContent = String(n).padStart(2, '0');
    mais.hidden = todos || n <= LIMITE;
    if (!inicial) grade.scrollTo({ left: 0 });
  };
  btns.forEach(b => b.addEventListener('click', () => filtrar(b.dataset.f)));
  mais.addEventListener('click', () => { todos = true; filtrar(btns.find(b => b.getAttribute('aria-pressed') === 'true').dataset.f); });
  filtrar('all', true);
  // setas do carrossel (celular): no fim volta ao começo
  const passoCarrossel = dir => {
    const vis = itens.find(i => !i.hidden);
    if (!vis) return;
    const gap = parseFloat(getComputedStyle(grade).columnGap) || 0;
    const largura = vis.getBoundingClientRect().width + gap;
    const fim = grade.scrollWidth - grade.clientWidth;
    const behavior = calmo ? 'auto' : 'smooth';
    if (dir > 0 && grade.scrollLeft >= fim - 4) grade.scrollTo({ left: 0, behavior });
    else if (dir < 0 && grade.scrollLeft <= 4) grade.scrollTo({ left: fim, behavior });
    else grade.scrollBy({ left: dir * largura, behavior });
  };
  $('[data-ant]').addEventListener('click', () => passoCarrossel(-1));
  $('[data-prox]').addEventListener('click', () => passoCarrossel(1));

  // pop-ups centrais: fichas de tratamento, perfis e visor
  const abrir = dlg => { if (!dlg.open) dlg.showModal(); doc.style.overflow = 'hidden'; };
  $$('dialog').forEach(dlg => {
    dlg.addEventListener('close', () => { if (!$$('dialog[open]').length) doc.style.overflow = ''; });
    dlg.addEventListener('click', e => { if (e.target === dlg) dlg.close(); });
    $$('[data-fecha]', dlg).forEach(b => b.addEventListener('click', () => dlg.close()));
  });
  $$('[data-abre]').forEach(el => {
    const ir = () => abrir(document.getElementById(el.dataset.abre));
    el.addEventListener('click', ir);
    if (el.tagName !== 'BUTTON') el.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); ir(); } });
  });

  const lb = $('#lb');
  const lbImg = $('[data-lb-img]', lb), lbLeg = $('[data-lb-leg]', lb), lbNum = $('[data-lb-num]', lb);
  const lbA = $('[data-lb-a]', lb), lbD = $('[data-lb-d]', lb);
  let grupo = [], idx = 0;
  const mostrar = i => {
    idx = (i + grupo.length) % grupo.length;
    const f = grupo[idx], ori = f.dataset.ori;
    lbImg.src = f.dataset.src;
    lbImg.alt = f.dataset.leg;
    lbLeg.textContent = f.dataset.leg;
    lbNum.textContent = `${idx + 1} / ${grupo.length}`;
    [lbA, lbD].forEach(tag => { tag.className = 'tag ' + (tag === lbA ? 'tag--a' : 'tag--d') + (ori ? ' tag--' + ori : ''); tag.style.display = ori ? 'block' : 'none'; });
  };
  $$('.foto[data-lb]').forEach(f => f.addEventListener('click', () => {
    grupo = $$(`.foto[data-lb="${f.dataset.lb}"]`).filter(x => !x.closest('[hidden]'));
    mostrar(grupo.indexOf(f));
    abrir(lb);
  }));
  $('[data-lb-ant]', lb).addEventListener('click', () => mostrar(idx - 1));
  $('[data-lb-prox]', lb).addEventListener('click', () => mostrar(idx + 1));
  lb.addEventListener('keydown', e => {
    if (e.key === 'ArrowRight') { e.preventDefault(); mostrar(idx + 1); }
    if (e.key === 'ArrowLeft') { e.preventDefault(); mostrar(idx - 1); }
  });
  let x0 = null;
  lb.addEventListener('touchstart', e => { x0 = e.touches[0].clientX; }, { passive: true });
  lb.addEventListener('touchend', e => {
    if (x0 === null) return;
    const dx = e.changedTouches[0].clientX - x0;
    if (Math.abs(dx) > 48) mostrar(idx + (dx < 0 ? 1 : -1));
    x0 = null;
  });
  const posicionarTags = () => {
    const r = lbImg.getBoundingClientRect(), p = lbImg.parentElement.getBoundingClientRect();
    lb.style.setProperty('--img-l', (r.left - p.left) + 'px');
    lb.style.setProperty('--img-t', (r.top - p.top) + 'px');
    lb.style.setProperty('--img-r', (p.right - r.right) + 'px');
    lb.style.setProperty('--img-b', (p.bottom - r.bottom) + 'px');
  };
  lbImg.addEventListener('load', posicionarTags);
  addEventListener('resize', () => { if (lb.open) posicionarTags(); });
})();
