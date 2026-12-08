/* Caeli Zelo · main.js (base: Zelo) */
(() => {
  document.body.classList.remove('no-js');
  const doc = document.documentElement;
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const calmo = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const TX = window.CAELI || {};

  // chave claro/escuro
  const chave = $('button[data-tema]');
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

  /* gota de vidro: mola k=260 c=24 (a mesma da versão 1), estica com a velocidade.
     Pela rolagem ela só troca de lugar; correr, só no clique (ou no cursor, nos tratamentos). */
  const fazerGota = barra => {
    const el = $('.gota', barra);
    const est = { x: 0, y: 0, w: 0, h: 0, vx: 0, vy: 0, vw: 0, vh: 0, tx: 0, ty: 0, tw: 0, th: 0, o: 0, quadro: 0, ultimo: 0, atual: null };
    const pintar = () => {
      const vx = Math.min(Math.abs(est.vx) / 2600, .2), vy = Math.min(Math.abs(est.vy) / 2600, .08);
      barra.style.setProperty('--gx', est.x.toFixed(2) + 'px');
      barra.style.setProperty('--gy', est.y.toFixed(2) + 'px');
      barra.style.setProperty('--gw', Math.max(0, est.w).toFixed(2) + 'px');
      barra.style.setProperty('--gh', Math.max(0, est.h).toFixed(2) + 'px');
      barra.style.setProperty('--gsx', (1 + vx - vy * .5).toFixed(4));
      barra.style.setProperty('--gsy', (1 + vy - vx * .55).toFixed(4));
      barra.style.setProperty('--go', String(est.o));
    };
    const passo = agora => {
      const dt = Math.min((agora - (est.ultimo || agora)) / 1000, 1 / 30);
      est.ultimo = agora;
      const k = 260, c = 24;
      for (const [p, v, t] of [['x', 'vx', 'tx'], ['y', 'vy', 'ty'], ['w', 'vw', 'tw'], ['h', 'vh', 'th']]) {
        est[v] += (k * (est[t] - est[p]) - c * est[v]) * dt;
        est[p] += est[v] * dt;
      }
      pintar();
      const parado = ['x', 'y', 'w', 'h'].every(p => Math.abs(est['t' + p] - est[p]) < .3) && Math.abs(est.vx) < 4 && Math.abs(est.vy) < 4;
      if (parado) {
        ['x', 'y', 'w', 'h'].forEach(p => { est[p] = est['t' + p]; est['v' + p] = 0; });
        pintar(); est.quadro = 0; est.ultimo = 0; return;
      }
      est.quadro = requestAnimationFrame(passo);
    };
    const ir = (alvo, correr) => {
      est.atual = alvo;
      if (!alvo) { est.o = 0; pintar(); return; }
      est.tx = alvo.offsetLeft; est.ty = alvo.offsetTop; est.tw = alvo.offsetWidth; est.th = alvo.offsetHeight;
      if (!correr || calmo || !est.o) {
        if (est.quadro) { cancelAnimationFrame(est.quadro); est.quadro = 0; est.ultimo = 0; }
        ['x', 'y', 'w', 'h'].forEach(p => { est[p] = est['t' + p]; est['v' + p] = 0; });
        est.o = 1; pintar(); return;
      }
      est.o = 1;
      if (!est.quadro) est.quadro = requestAnimationFrame(passo);
    };
    if (el) barra.classList.add('liquido--vivo');
    new ResizeObserver(() => ir(est.atual, false)).observe(barra);
    return { ir, est };
  };

  // seção atual: acende no menu e dá nome à ilha (celular)
  const nowLabel = $('#nowLabel');
  const navLinks = $$('.nav a, .dlink');
  const nav = $('.nav');
  const gotaNav = fazerGota(nav);
  const linksNav = $$('a', nav);
  let atual = '', travado = 0, secaoAtual = '';
  const marcarNav = id => {
    secaoAtual = id;
    navLinks.forEach(a => a.classList.toggle('on', a.getAttribute('href') === `#${id}`));
    if (!travado) {
      const a = linksNav.find(x => x.getAttribute('href') === `#${id}`) || null;
      if (a !== gotaNav.est.atual) gotaNav.ir(a, false);
    }
  };
  // clique no menu: a gota corre até o item enquanto a página rola
  const destravar = () => { travado = 0; marcarNav(secaoAtual); };
  linksNav.forEach(a => a.addEventListener('click', () => {
    gotaNav.ir(a, true);
    clearTimeout(travado);
    travado = setTimeout(destravar, 1400);
  }));
  addEventListener('scrollend', () => { if (travado) { clearTimeout(travado); destravar(); } });
  addEventListener('wheel', () => { if (travado) { clearTimeout(travado); destravar(); } }, { passive: true });
  const setNow = (nome, id) => {
    marcarNav(id);
    if (nome === atual) return;
    atual = nome;
    nowLabel.classList.add('swap');
    setTimeout(() => { nowLabel.textContent = nome; nowLabel.classList.remove('swap'); }, 180);
  };
  const secIo = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) setNow(e.target.dataset.name, e.target.id);
  }), { rootMargin: '-45% 0px -50% 0px' });
  $$('[data-name]').forEach(sec => secIo.observe(sec));
  // o herói não tem item no menu: perto do topo a gota some
  addEventListener('scroll', () => { if (scrollY < innerHeight * .4 && secaoAtual !== 'top' && !travado) marcarNav('top'); }, { passive: true });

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
  const gotaFiltros = fazerGota($('.filters'));
  let todos = false;
  const LIMITE = itens.filter(i => !i.hasAttribute('data-extra')).length;
  const filtrar = (f, inicial) => {
    btns.forEach(x => x.setAttribute('aria-pressed', x.dataset.f === f));
    const ativo = btns.find(x => x.dataset.f === f);
    const bar = ativo.parentElement;
    const ra = ativo.getBoundingClientRect(), rb = bar.getBoundingClientRect();
    gotaFiltros.ir(ativo, !inicial);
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

  // tratamentos: com mouse, a gota segue o cursor de linha em linha
  const indice = $('.index.liquido');
  if (indice && matchMedia('(hover: hover) and (pointer: fine)').matches) {
    const gotaIdx = fazerGota(indice);
    const linhas = $$('.index__row', indice);
    const sob = r => { linhas.forEach(x => x.classList.toggle('sob', x === r)); gotaIdx.ir(r, true); };
    linhas.forEach(r => { r.addEventListener('pointerenter', () => sob(r)); r.addEventListener('focus', () => sob(r)); });
    indice.addEventListener('pointerleave', () => { linhas.forEach(x => x.classList.remove('sob')); gotaIdx.est.o = 0; gotaIdx.ir(null); });
    indice.addEventListener('focusout', e => { if (!indice.contains(e.relatedTarget)) { linhas.forEach(x => x.classList.remove('sob')); gotaIdx.ir(null); } });
  } else if (indice) indice.classList.remove('liquido');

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

  // link direto para uma ficha ou perfil (a página de links usa #d-implantes, #p-eliete...)
  const abrirPeloEndereco = () => {
    const alvo = location.hash.length > 1 && document.getElementById(decodeURIComponent(location.hash.slice(1)));
    if (alvo && alvo.tagName === 'DIALOG') {
      abrir(alvo);
      alvo.addEventListener('close', () => history.replaceState(null, '', location.pathname + location.search), { once: true });
    }
  };
  abrirPeloEndereco();
  addEventListener('hashchange', abrirPeloEndereco);

  /* ---------- formulário qualificador (padrão GR 2) ---------- */
  const form = $('#form');
  if (!form) return;
  const nome = $('#f-nome', form), tel = $('#f-tel', form);
  const grupos = ['trat', 'quando', 'hora'];
  const NOME_RUIM = /[^A-Za-zÀ-ÖØ-öø-ÿ'’\- ]/g;
  const limparNome = v => v.replace(NOME_RUIM, '').replace(/ {2,}/g, ' ').replace(/^ +/, '');
  // só dígitos; o 55 sai quando é código do país (veio com +55, ou sobra DDD + número depois dele). DDD 55 fica.
  const digitosTel = bruto => {
    let d = bruto.replace(/\D/g, '');
    if (/^\s*\+\s*55/.test(bruto) || (d.startsWith('55') && d.length >= 12)) d = d.slice(2);
    return d.replace(/^0+/, '').slice(0, 11);
  };
  const mascara = d => {
    if (!d) return '';
    if (d.length <= 2) return '(' + d;
    const ddd = d.slice(0, 2), r = d.slice(2);
    if (d.length <= 6) return `(${ddd}) ${r}`;
    if (d.length <= 10) return `(${ddd}) ${r.slice(0, 4)}-${r.slice(4)}`;
    return `(${ddd}) ${r.slice(0, 5)}-${r.slice(5)}`;
  };
  const telValido = d => /^[1-9][1-9]\d{8,9}$/.test(d) && (d.length === 11 ? d[2] === '9' : /[2-5]/.test(d[2]));
  const erro = (caixa, msg) => {
    caixa.classList.toggle('tem-erro', !!msg);
    $('.erro', caixa).textContent = msg || '';
    const campo = $('input:not([type="radio"])', caixa);
    if (campo) campo.setAttribute('aria-invalid', msg ? 'true' : 'false');
  };

  nome.addEventListener('beforeinput', e => {
    if (e.data && e.inputType.startsWith('insert') && e.inputType !== 'insertFromPaste' && NOME_RUIM.test(e.data)) e.preventDefault();
    NOME_RUIM.lastIndex = 0;
  });
  nome.addEventListener('input', () => {
    const v = limparNome(nome.value);
    if (v !== nome.value) { const p = nome.selectionStart - (nome.value.length - v.length); nome.value = v; nome.setSelectionRange(Math.max(0, p), Math.max(0, p)); }
    if (nome.closest('.campo').classList.contains('tem-erro')) validarNome();
  });
  nome.addEventListener('paste', e => {
    e.preventDefault();
    const txt = limparNome((e.clipboardData || window.clipboardData).getData('text').replace(/\s+/g, ' '));
    const ini = nome.selectionStart, fim = nome.selectionEnd;
    nome.value = limparNome(nome.value.slice(0, ini) + txt + nome.value.slice(fim)).slice(0, 80);
    const p = Math.min(ini + txt.length, nome.value.length);
    nome.setSelectionRange(p, p);
    nome.dispatchEvent(new Event('input'));
  });

  tel.addEventListener('beforeinput', e => {
    if (e.inputType !== 'insertText' || !e.data) return;
    if (/\D/.test(e.data)) { e.preventDefault(); return; }
    // até 11 dígitos; com 55 na frente, deixa digitar o número inteiro para tirar o código do país
    const d = tel.value.replace(/\D/g, '');
    const limite = d.startsWith('55') ? 13 : 11;
    if (d.length >= limite && tel.selectionStart === tel.selectionEnd) e.preventDefault();
  });
  const aplicarTel = bruto => {
    tel.value = mascara(digitosTel(bruto));
    if (tel.closest('.campo').classList.contains('tem-erro')) validarTel();
  };
  tel.addEventListener('input', () => aplicarTel(tel.value));
  tel.addEventListener('paste', e => { e.preventDefault(); aplicarTel((e.clipboardData || window.clipboardData).getData('text')); });

  const validarNome = () => {
    const ok = nome.value.replace(/[^A-Za-zÀ-ÖØ-öø-ÿ]/g, '').length >= 2;
    erro(nome.closest('.campo'), ok ? '' : TX.e_nome);
    return ok;
  };
  const validarTel = () => {
    const ok = telValido(digitosTel(tel.value));
    erro(tel.closest('.campo'), ok ? '' : TX.e_tel);
    return ok;
  };
  const escolhido = g => $(`input[name="${g}"]:checked`, form);
  const validarGrupo = g => {
    const ok = !!escolhido(g);
    erro($(`input[name="${g}"]`, form).closest('.campo'), ok ? '' : TX.e_opcao);
    return ok;
  };
  nome.addEventListener('blur', () => { if (nome.value) validarNome(); });
  tel.addEventListener('blur', () => { if (tel.value) validarTel(); });
  grupos.forEach(g => $$(`input[name="${g}"]`, form).forEach(r => r.addEventListener('change', () => validarGrupo(g))));

  form.addEventListener('submit', e => {
    e.preventDefault();
    nome.value = limparNome(nome.value).trim();
    aplicarTel(tel.value);
    const oks = [validarNome(), validarTel(), ...grupos.map(validarGrupo)];
    if (oks.includes(false)) {
      const k = oks.indexOf(false);
      (k === 0 ? nome : k === 1 ? tel : $(`input[name="${grupos[k - 2]}"]`, form)).focus();
      return;
    }
    const d = digitosTel(tel.value);
    const dados = { nome: nome.value, whatsapp: d, tratamento: escolhido('trat').value, quando: escolhido('quando').value, horario: escolhido('hora').value };
    // lead na planilha (Apps Script); não espera resposta para não segurar o WhatsApp
    if (form.dataset.planilha) {
      const corpo = new URLSearchParams({ ...dados, idioma: TX.idioma || 'pt', pagina: location.href, data: new Date().toISOString() });
      try { fetch(form.dataset.planilha, { method: 'POST', mode: 'no-cors', keepalive: true, body: corpo }); } catch (_) { /* segue para o WhatsApp */ }
    }
    const msg = TX.zap_form.replace('{nome}', dados.nome).replace('{tel}', mascara(d)).replace('{trat}', dados.tratamento)
      .replace('{quando}', dados.quando).replace('{hora}', dados.horario);
    const url = `https://wa.me/${TX.zap}?text=${encodeURIComponent(msg)}`;
    const ok = $('.form__ok', form);
    $('[data-zap-ok]', ok).href = url;
    ok.hidden = false;
    const w = window.open(url, '_blank');
    if (w) w.opener = null; else location.href = url;
  });
})();
