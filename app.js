
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const IMG = (id, w = 900) => `https://lh3.googleusercontent.com/d/${id}=w${w}`;
const THUMB = id => `https://drive.google.com/thumbnail?id=${id}&sz=w800`;
const PREV = id => `https://drive.google.com/file/d/${id}/preview`;
const mediaThumb = m => m.t === 'vid' ? THUMB(m.id) : IMG(m.id, 600);
const el = (t, c, h) => { const e = document.createElement(t); if (c) e.className = c; if (h != null) e.innerHTML = h; return e; };
const esc = s => String(s).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));

// ----- lightbox (images at natural aspect, never cropped) -----
const lb = el('div', 'lb', '<button class="x mono">Close</button><button class="pv mono">Prev</button><img alt=""><button class="nx mono">Next</button><div class="cnt mono"></div>');
document.body.append(lb);
const lbImg = lb.querySelector('img'), lbCnt = lb.querySelector('.cnt');
let set = [], at = 0;
const show = i => { at = (i + set.length) % set.length; lbImg.src = IMG(set[at], 1800); lbCnt.textContent = (at + 1) + ' / ' + set.length; };
window.openLb = (ids, i) => { set = ids; show(i); lb.classList.add('on'); };
lb.querySelector('.x').onclick = () => lb.classList.remove('on');
lb.querySelector('.pv').onclick = () => show(at - 1);
lb.querySelector('.nx').onclick = () => show(at + 1);
lb.onclick = e => { if (e.target === lb) lb.classList.remove('on'); };
addEventListener('keydown', e => { if (!lb.classList.contains('on')) return;
  if (e.key === 'Escape') lb.classList.remove('on'); if (e.key === 'ArrowLeft') show(at - 1); if (e.key === 'ArrowRight') show(at + 1); });

// ----- hover preview that follows the cursor -----
const peek = el('div', 'peek', '<img alt="">'); document.body.append(peek);
const peekImg = peek.querySelector('img');
let px = 0, py = 0, tx = 0, ty = 0, raf = 0;
const loop = () => { px += (tx - px) * .18; py += (ty - py) * .18; peek.style.transform = `translate(${px}px,${py}px)`; raf = peek.classList.contains('on') ? requestAnimationFrame(loop) : 0; };
window.bindPeek = root => root.querySelectorAll('[data-peek]').forEach(a => {
  a.addEventListener('mouseenter', e => { peekImg.src = a.dataset.peek; tx = px = e.clientX + 28; ty = py = e.clientY - 60; peek.classList.add('on'); if (!raf) raf = requestAnimationFrame(loop); });
  a.addEventListener('mousemove', e => { tx = e.clientX + 28; ty = Math.min(e.clientY - 60, innerHeight - peek.offsetHeight - 16); });
  a.addEventListener('mouseleave', () => peek.classList.remove('on'));
});

// ----- text rows with hover image -----
window.workRows = (items, hrefFn, small) => {
  const ul = el('ul', 'work-list' + (small ? ' sm' : ''));
  items.forEach(it => {
    const li = el('li', 'rv'); const a = el('a'); a.href = hrefFn(it); a.dataset.peek = it.preview;
    a.innerHTML = `<img class="rt" loading="lazy" alt="" src="${esc(it.preview)}"><span class="t">${esc(it.title)}</span><span class="lead"></span><span class="arr">→</span>`;
    li.append(a); ul.append(li);
  });
  bindPeek(ul); return ul;
};

// ----- natural-aspect gallery -----
window.gallery = (media, title) => {
  const ids = media.filter(m => m.t === 'img').map(m => m.id);
  const g = el('div', 'gallery');
  ids.forEach((id, i) => {
    const f = el('figure', 'rv'); const im = new Image(); im.loading = 'lazy'; im.alt = title + ' ' + (i + 1); im.src = IMG(id, 1400);
    im.onload = () => { const r = im.naturalWidth / im.naturalHeight; f.style.flex = `${r} 1 ${Math.round(r * 300)}px`; f.style.maxWidth = Math.round(r * 760) + 'px'; };
    f.append(im); f.onclick = () => openLb(ids, i); g.append(f);
  }); return g;
};
// ----- video at its own aspect ratio -----
window.videoBox = (id, title) => {
  const box = el('div', 'vid rv'); const probe = new Image(); let done = false;
  const build = r => { if (done) return; done = true; box.style.setProperty('--r', r);
    const f = document.createElement('iframe'); f.src = PREV(id); f.title = title; f.allow = 'autoplay; fullscreen'; f.allowFullscreen = true; box.append(f); };
  probe.onload = () => build(probe.naturalWidth / probe.naturalHeight); probe.onerror = () => build(16 / 9); setTimeout(() => build(16 / 9), 4000);
  probe.src = THUMB(id); return box;
};

// ----- shared page behaviour -----
document.querySelectorAll('[data-mail]').forEach(a => { a.href = window.EMAIL_HREF || '#'; a.target = '_blank'; a.rel = 'noopener noreferrer'; });
const yr = document.getElementById('yr'); if (yr) yr.textContent = new Date().getFullYear();
const nav = document.querySelector('.nav');
addEventListener('scroll', () => nav.classList.toggle('scrolled', scrollY > 10), { passive: true });
window.finishPage = () => {
  document.querySelectorAll('.split').forEach(elm => { let i = 0;
    const wrap = node => [...node.childNodes].forEach(n => {
      if (n.nodeType === 3) { const f = document.createDocumentFragment();
        n.textContent.split(/(\s+)/).forEach(part => { if (!part) return; if (/^\s+$/.test(part)) { f.append(part); return; }
          const s = document.createElement('span'); s.className = 'w'; s.textContent = part; s.style.animationDelay = (120 + i++ * 55) + 'ms'; f.append(s); });
        n.replaceWith(f); } else wrap(n); });
    wrap(elm); });
  if (!reduce && 'IntersectionObserver' in window) {
    document.documentElement.classList.add('reveal-on');
    const io = new IntersectionObserver(es => { let n = 0; es.forEach(e => { if (!e.isIntersecting) return;
      e.target.style.transitionDelay = Math.min(n++, 6) * 80 + 'ms'; e.target.classList.add('in'); io.unobserve(e.target); }); }, { rootMargin: '0px 0px -6% 0px' });
    document.querySelectorAll('.rv').forEach(e => io.observe(e));
  }
  document.querySelectorAll('.nav nav a, a.anim').forEach(a => {
    if (a.querySelector('.lk')) return; const txt = a.textContent; a.textContent = ''; a.setAttribute('aria-label', txt);
    const box = document.createElement('span'); box.className = 'lk'; box.setAttribute('aria-hidden', 'true');
    [...txt].forEach((c, i) => { const s = document.createElement('span'); s.className = 'ch'; s.textContent = c; s.style.transitionDelay = i * 18 + 'ms'; box.append(s); });
    a.append(box); });
};
