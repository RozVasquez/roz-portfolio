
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

// ----- natural-aspect gallery (static markup; flex ratio set from each image) -----
document.querySelectorAll('.gallery').forEach(g => {
  const ids = JSON.parse(g.dataset.ids);
  g.querySelectorAll('figure').forEach((f, i) => {
    const im = f.querySelector('img');
    if (g.classList.contains('grid4')) { f.onclick = () => openLb(ids, i); return; }
    const fit = () => { const r = im.naturalWidth / im.naturalHeight; f.style.flex = `${r} 1 ${Math.round(r * 300)}px`; f.style.maxWidth = Math.round(r * 760) + 'px'; };
    im.complete && im.naturalWidth ? fit() : im.addEventListener('load', fit);
    f.onclick = () => openLb(ids, i);
  });
});
// ----- video at its own aspect ratio -----
document.querySelectorAll('.vid[data-vid]').forEach(box => {
  const id = box.dataset.vid, probe = new Image(); let done = false;
  const build = r => { if (done) return; done = true; box.style.setProperty('--r', r);
    const f = document.createElement('iframe'); f.src = PREV(id); f.title = box.dataset.title; f.allow = 'autoplay; fullscreen'; f.allowFullscreen = true; box.append(f); };
  probe.onload = () => build(probe.naturalWidth / probe.naturalHeight); probe.onerror = () => build(16 / 9); setTimeout(() => build(16 / 9), 4000);
  probe.src = THUMB(id);
});
bindPeek(document);

// ----- shared page behaviour -----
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

finishPage();

(function(){var b=document.getElementById('tt');if(!b)return;var r=document.documentElement;
function lab(){b.textContent=r.getAttribute('data-theme')==='dark'?'Light':'Dark'}lab();
b.addEventListener('click',function(){var d=r.getAttribute('data-theme')==='dark';
if(d)r.removeAttribute('data-theme');else r.setAttribute('data-theme','dark');
try{localStorage.setItem('theme',d?'light':'dark')}catch(e){}lab()})})();

(function(){var w=document.querySelectorAll('.hi-h .rot em');if(w.length<2)return;
if(window.matchMedia('(prefers-reduced-motion:reduce)').matches)return;
var i=0;setInterval(function(){var o=w[i];i=(i+1)%w.length;o.classList.remove('on');o.classList.add('out');
setTimeout(function(){o.classList.remove('out')},650);w[i].classList.add('on')},2400)})();
