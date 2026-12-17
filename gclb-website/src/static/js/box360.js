/* GulfCoast PostOp Kit: interactive 360° box. Works for every .box3d-widget on the page. */
(function () {
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function clampX(v) { return Math.max(-75, Math.min(15, v)); }
  function init(w) {
    if (w.dataset.ready) return; w.dataset.ready = '1';
    var stage = w.querySelector('.box3d-stage'), box = w.querySelector('.box3d');
    var openBtn = w.querySelector('[data-box3d="open"]'), spinBtn = w.querySelector('[data-box3d="spin"]');
    var rx = -22, ry = -35, spinning = !reduce, visible = false, dragging = false, lx = 0, ly = 0;
    var touched = false, autoTimer = null; /* auto-open once, unless the visitor already took over */
    function apply() { box.style.setProperty('--rx', rx + 'deg'); box.style.setProperty('--ry', ry + 'deg'); }
    function setSpin(on) { spinning = on; spinBtn.textContent = on ? 'Pause spin' : 'Spin'; spinBtn.setAttribute('aria-pressed', on); }
    setSpin(spinning);
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (e) { visible = e[0].isIntersecting; }).observe(stage);
      /* Open the box on its own once most of it has scrolled into view (after a short spin). */
      var auto = new IntersectionObserver(function (e) {
        if (!e[0].isIntersecting) { clearTimeout(autoTimer); autoTimer = null; return; } /* scrolled past too fast: wait for next time */
        if (touched || autoTimer) return;
        autoTimer = setTimeout(function () { auto.disconnect(); if (!touched && !box.classList.contains('open')) setOpen(true); }, reduce ? 0 : 1200);
      }, { threshold: 0.6 });
      auto.observe(stage);
    } else { visible = true; }
    function takeOver() { touched = true; if (autoTimer) { clearTimeout(autoTimer); } }
    (function loop() { if (spinning && visible && !dragging) { ry -= 0.3; apply(); } requestAnimationFrame(loop); })();
    stage.addEventListener('pointerdown', function (e) { dragging = true; lx = e.clientX; ly = e.clientY; stage.setPointerCapture(e.pointerId); stage.classList.add('dragging'); takeOver(); setSpin(false); });
    stage.addEventListener('pointermove', function (e) { if (!dragging) return; ry += (e.clientX - lx) * 0.5; rx = clampX(rx - (e.clientY - ly) * 0.35); lx = e.clientX; ly = e.clientY; apply(); });
    ['pointerup', 'pointercancel'].forEach(function (t) { stage.addEventListener(t, function () { dragging = false; stage.classList.remove('dragging'); }); });
    stage.addEventListener('keydown', function (e) {
      var k = { ArrowLeft: [0, -10], ArrowRight: [0, 10], ArrowUp: [5, 0], ArrowDown: [-5, 0] }[e.key]; if (!k) return;
      e.preventDefault(); takeOver(); setSpin(false); rx = clampX(rx + k[0]); ry += k[1]; apply();
    });
    spinBtn.addEventListener('click', function () { takeOver(); setSpin(!spinning); });
    openBtn.addEventListener('click', function () { takeOver(); setOpen(!box.classList.contains('open')); });
    function setOpen(open) {
      box.classList.toggle('open', open);
      box.style.setProperty('--lid', open ? '118deg' : '0deg');
      openBtn.textContent = open ? 'Close the box' : 'Open the box'; openBtn.setAttribute('aria-pressed', open);
      if (open) {
        setSpin(false); box.classList.add('easing'); rx = -52; ry = Math.round(ry / 360) * 360 - 20; apply();
        setTimeout(function () { box.classList.remove('easing'); }, 900);
      }
    }
  }
  function all() { document.querySelectorAll('.box3d-widget').forEach(init); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', all); else all();
})();
