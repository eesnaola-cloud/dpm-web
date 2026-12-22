/* DPM — comportamiento del sitio. Sin dependencias. */
(function () {
  'use strict';

  /* ---------------------------------------------------------------------
     Menú mobile
     --------------------------------------------------------------------- */
  var toggle = document.querySelector('.nav__toggle');
  var links = document.getElementById('nav-links');

  if (toggle && links) {
    var mq = window.matchMedia('(max-width: 860px)');

    var sync = function () {
      if (mq.matches) {
        links.hidden = toggle.getAttribute('aria-expanded') !== 'true';
      } else {
        links.hidden = false;
        toggle.setAttribute('aria-expanded', 'false');
      }
    };

    toggle.addEventListener('click', function () {
      var open = toggle.getAttribute('aria-expanded') === 'true';
      toggle.setAttribute('aria-expanded', String(!open));
      sync();
    });

    links.addEventListener('click', function (e) {
      if (e.target.closest('a') && mq.matches) {
        toggle.setAttribute('aria-expanded', 'false');
        sync();
      }
    });

    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') {
        toggle.setAttribute('aria-expanded', 'false');
        sync();
        toggle.focus();
      }
    });

    if (mq.addEventListener) mq.addEventListener('change', sync);
    sync();
  }

  /* ---------------------------------------------------------------------
     Pestañas de servicios
     --------------------------------------------------------------------- */
  var tablist = document.querySelector('[role="tablist"]');

  if (tablist) {
    var tabs = Array.prototype.slice.call(tablist.querySelectorAll('[role="tab"]'));

    var select = function (tab, focus) {
      tabs.forEach(function (t) {
        var on = t === tab;
        t.setAttribute('aria-selected', String(on));
        t.tabIndex = on ? 0 : -1;
        var panel = document.getElementById(t.getAttribute('aria-controls'));
        if (panel) panel.hidden = !on;
      });
      if (focus) tab.focus();
      if (history.replaceState) {
        history.replaceState(null, '', '#' + tab.dataset.slug);
      }
    };

    tabs.forEach(function (tab) {
      tab.addEventListener('click', function () { select(tab, false); });
    });

    tablist.addEventListener('keydown', function (e) {
      var i = tabs.indexOf(document.activeElement);
      if (i < 0) return;
      var next = null;
      if (e.key === 'ArrowRight' || e.key === 'ArrowDown') next = tabs[(i + 1) % tabs.length];
      if (e.key === 'ArrowLeft' || e.key === 'ArrowUp') next = tabs[(i - 1 + tabs.length) % tabs.length];
      if (e.key === 'Home') next = tabs[0];
      if (e.key === 'End') next = tabs[tabs.length - 1];
      if (next) { e.preventDefault(); select(next, true); }
    });

    // Permite enlazar directo a un servicio: /servicios/#performance-marketing
    var hash = window.location.hash.replace('#', '');
    if (hash) {
      var target = tabs.filter(function (t) { return t.dataset.slug === hash; })[0];
      if (target) select(target, false);
    }
  }

  /* ---------------------------------------------------------------------
     Rastro de imágenes del hero
     Las imágenes aparecen cada 100px de recorrido del cursor y se
     deslizan hasta él. Se desactiva en pantallas chicas y si el sistema
     pide menos movimiento.
     --------------------------------------------------------------------- */
  var trail = document.querySelector('.trail');
  if (!trail) return;

  var host = trail.parentNode;
  var imgs = Array.prototype.slice.call(trail.querySelectorAll('img'));

  if (!imgs.length) return;
  if (!window.matchMedia('(min-width: 768px)').matches) return;
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  // Las imágenes del rastro están marcadas como lazy para que los celulares
  // no las bajen nunca. Acá ya sabemos que el efecto va a correr, así que las
  // forzamos a cargar: si no, la primera aparece recién al mover el mouse.
  imgs.forEach(function (img) {
    img.loading = 'eager';
    if (!img.complete) {
      var src = img.getAttribute('src');
      img.removeAttribute('src');
      img.setAttribute('src', src);
    }
  });

  var mouse = { x: 0, y: 0 };
  var cache = { x: null, y: null };
  var last = { x: 0, y: 0 };
  var idx = 0;
  var z = 1;
  var THRESHOLD = 100;
  var EASE = 'cubic-bezier(0.16, 1, 0.3, 1)';

  var lerp = function (a, b, n) { return (1 - n) * a + n * b; };

  host.addEventListener('mousemove', function (e) {
    var r = host.getBoundingClientRect();
    mouse.x = e.clientX - r.left;
    mouse.y = e.clientY - r.top;
  });

  var reveal = function () {
    var el = imgs[idx];
    var w = el.offsetWidth;
    var h = el.offsetHeight;

    if (el.fadeTimer) clearTimeout(el.fadeTimer);

    el.style.transition = 'none';
    el.style.zIndex = String(z);
    el.style.opacity = '1';
    el.style.transform = 'translate(' + (cache.x - w / 2) + 'px,' + (cache.y - h / 2) + 'px)';

    void el.offsetWidth; // fuerza el reflow para que la transición arranque

    el.style.transition = 'transform 0.9s ' + EASE;
    el.style.transform = 'translate(' + (mouse.x - w / 2) + 'px,' + (mouse.y - h / 2) + 'px)';

    el.fadeTimer = setTimeout(function () {
      el.style.transition = 'transform 0.9s ' + EASE + ', opacity 1.1s ease';
      el.style.opacity = '0';
    }, 650);
  };

  var loop = function () {
    if (cache.x === null) { cache.x = mouse.x; cache.y = mouse.y; }

    var d = Math.hypot(last.x - mouse.x, last.y - mouse.y);
    cache.x = lerp(cache.x, mouse.x, 0.1);
    cache.y = lerp(cache.y, mouse.y, 0.1);

    if (d > THRESHOLD) {
      reveal();
      z += 1;
      idx = idx < imgs.length - 1 ? idx + 1 : 0;
      last = { x: mouse.x, y: mouse.y };
    }

    requestAnimationFrame(loop);
  };

  requestAnimationFrame(loop);
})();
