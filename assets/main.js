/* ==========================================================================
   Scrapbook Portfolio — Vanilla JS Interactions & Purposeful Animations
   ========================================================================== */
(function () {
  'use strict';

  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var finePointer = window.matchMedia('(hover: hover) and (pointer: fine)').matches;

  /* ------------------------------------------------------------------------
     1. Footer Year
     ------------------------------------------------------------------------ */
  var yearEl = document.getElementById('year');
  if (yearEl) yearEl.textContent = String(new Date().getFullYear());

  /* ------------------------------------------------------------------------
     2. Mobile Menu (accessible paper drawer)
     ------------------------------------------------------------------------ */
  var burger = document.querySelector('.burger');
  var menu = document.getElementById('menu');
  var closeMenu = function (returnFocus) {
    if (!burger || !menu) return;
    menu.classList.remove('open');
    burger.setAttribute('aria-expanded', 'false');
    if (returnFocus) burger.focus();
  };

  if (burger && menu) {
    burger.addEventListener('click', function () {
      var open = menu.classList.toggle('open');
      burger.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    menu.addEventListener('click', function (e) {
      if (e.target.closest('a')) closeMenu(false);
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && menu.classList.contains('open')) closeMenu(true);
    });
  }

  /* ------------------------------------------------------------------------
     3. Header Auto-Hide, Red Scroll Progress Bar, Timeline Red String
     ------------------------------------------------------------------------ */
  var header = document.getElementById('site-header');
  var progressBar = document.querySelector('.scroll-progress-bar');
  var timeline = document.querySelector('[data-timeline]');
  var timelineFill = timeline ? timeline.querySelector('.timeline-fill') : null;
  var lastY = window.scrollY;
  var scrollTicking = false;

  var updateScroll = function () {
    var y = window.scrollY;
    var docH = document.documentElement.scrollHeight - window.innerHeight;
    var pct = docH > 0 ? Math.min(1, Math.max(0, y / docH)) : 0;

    if (progressBar) {
      progressBar.style.transform = 'scaleX(' + pct.toFixed(4) + ')';
    }

    if (header) {
      header.classList.toggle('is-scrolled', y > 20);
      var menuOpen = menu && menu.classList.contains('open');
      var focusInHeader = header.contains(document.activeElement);
      if (y > 140 && y > lastY + 6 && !menuOpen && !focusInHeader) {
        header.classList.add('is-hidden');
      } else if (y < lastY - 4 || y <= 80) {
        header.classList.remove('is-hidden');
      }
    }

    if (timeline && timelineFill && !reduceMotion) {
      var rect = timeline.getBoundingClientRect();
      var vh = window.innerHeight;
      var progress = (vh * 0.72 - rect.top) / Math.max(1, rect.height);
      timelineFill.style.transform = 'scaleY(' + Math.min(1, Math.max(0, progress)).toFixed(4) + ')';
    }

    lastY = y;
    scrollTicking = false;
  };

  window.addEventListener('scroll', function () {
    if (scrollTicking) return;
    scrollTicking = true;
    requestAnimationFrame(updateScroll);
  }, { passive: true });
  requestAnimationFrame(updateScroll);

  var backTop = document.querySelector('.back-top');
  if (backTop) {
    backTop.addEventListener('click', function () {
      window.scrollTo({ top: 0, behavior: reduceMotion ? 'auto' : 'smooth' });
      var h1 = document.querySelector('h1');
      if (h1) {
        h1.setAttribute('tabindex', '-1');
        h1.focus({ preventScroll: true });
      }
    });
  }

  /* ------------------------------------------------------------------------
     4. Active Nav Section Highlight
     ------------------------------------------------------------------------ */
  var navLinks = Array.prototype.slice.call(document.querySelectorAll('.nav-link'));
  var sections = navLinks
    .map(function (a) { return document.querySelector(a.getAttribute('href')); })
    .filter(Boolean);

  if ('IntersectionObserver' in window && sections.length) {
    var navIo = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        var id = '#' + en.target.id;
        navLinks.forEach(function (a) {
          a.classList.toggle('is-active', a.getAttribute('href') === id);
        });
      });
    }, { rootMargin: '-32% 0px -56% 0px' });
    sections.forEach(function (sec) { navIo.observe(sec); });
  }

  /* ------------------------------------------------------------------------
     5. Hero Rotating Handwritten Role
     ------------------------------------------------------------------------ */
  var roleEl = document.querySelector('.hero-role');
  if (roleEl && !reduceMotion) {
    try {
      var roles = JSON.parse(roleEl.getAttribute('data-roles') || '[]');
      if (roles.length > 1) {
        var rIdx = 0;
        setInterval(function () {
          if (document.hidden) return;
          roleEl.classList.add('is-swapping');
          setTimeout(function () {
            rIdx = (rIdx + 1) % roles.length;
            roleEl.textContent = roles[rIdx];
            roleEl.classList.remove('is-swapping');
          }, 240);
        }, 3200);
      }
    } catch (_) { /* ignore */ }
  }

  /* ------------------------------------------------------------------------
     6. Pause Continuous Animations (Marquee & Stamp Badge) Offscreen / Hidden
     ------------------------------------------------------------------------ */
  var continuous = document.querySelectorAll('.marquee-band, .stamp-badge');
  if ('IntersectionObserver' in window && continuous.length && !reduceMotion) {
    var visMap = new WeakMap();
    var syncPause = function (el) {
      el.classList.toggle('is-paused', document.hidden || !visMap.get(el));
    };
    var cIo = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        visMap.set(en.target, en.isIntersecting);
        syncPause(en.target);
      });
    }, { threshold: 0.01 });
    continuous.forEach(function (el) { cIo.observe(el); });
    document.addEventListener('visibilitychange', function () {
      continuous.forEach(syncPause);
    });
  }

  /* ------------------------------------------------------------------------
     7. Scroll Reveal, Fact Count-Up & Debug Log Typing
     ------------------------------------------------------------------------ */
  var animateCount = function (el) {
    var target = parseFloat(el.getAttribute('data-count'));
    if (isNaN(target)) return;
    var dec = parseInt(el.getAttribute('data-dec') || '0', 10);
    var suffix = el.getAttribute('data-suffix') || '';
    var start = performance.now();
    var dur = 850;
    var step = function (now) {
      var t = Math.min(1, (now - start) / dur);
      var eased = 1 - Math.pow(1 - t, 3);
      el.textContent = (target * eased).toFixed(dec) + suffix;
      if (t < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  };

  var playLog = function (box) {
    if (box.classList.contains('is-typed')) return;
    var cmdEl = box.querySelector('[data-log-cmd]');
    var lines = box.querySelectorAll('[data-log-line]');
    var fullCmd = cmdEl ? cmdEl.textContent : '';

    if (reduceMotion || !cmdEl) {
      box.classList.add('is-typed');
      return;
    }

    cmdEl.textContent = '';
    var idx = 0;
    var tick = function () {
      idx += 1;
      cmdEl.textContent = fullCmd.slice(0, idx);
      if (idx < fullCmd.length) {
        setTimeout(tick, 32);
      } else {
        box.classList.add('is-typed');
        lines.forEach(function (line, i) {
          line.style.transitionDelay = (i * 130) + 'ms';
        });
      }
    };
    tick();
  };

  var reveals = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && !reduceMotion) {
    var rIo = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        var el = en.target;
        var delay = parseInt(el.getAttribute('data-delay') || '0', 10);
        if (delay) el.style.transitionDelay = delay + 'ms';
        el.classList.add('in');

        var counter = el.querySelector('[data-count]');
        if (counter) setTimeout(function () { animateCount(counter); }, delay);

        if (el.hasAttribute('data-log-terminal')) playLog(el);
        rIo.unobserve(el);
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.05 });

    reveals.forEach(function (el) { rIo.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add('in'); });
    document.querySelectorAll('[data-log-terminal]').forEach(function (b) { b.classList.add('is-typed'); });
  }

  /* ------------------------------------------------------------------------
     8. Native <dialog> Case Study Modals + Image Gallery Switcher
     ------------------------------------------------------------------------ */
  document.querySelectorAll('[data-open-modal]').forEach(function (trigger) {
    var modalId = trigger.getAttribute('data-open-modal');
    var dialog = document.getElementById(modalId);
    if (!dialog || typeof dialog.showModal !== 'function') return;

    trigger.addEventListener('click', function () {
      dialog.showModal();
      document.body.style.overflow = 'hidden';
    });

    var closeBtn = dialog.querySelector('[data-close-modal]');
    if (closeBtn) {
      closeBtn.addEventListener('click', function () { dialog.close(); });
    }

    dialog.addEventListener('click', function (e) {
      if (e.target === dialog) dialog.close();
    });

    dialog.addEventListener('close', function () {
      document.body.style.overflow = '';
      trigger.focus();
    });
  });

  document.querySelectorAll('[data-modal-gallery]').forEach(function (gal) {
    var imgs = gal.querySelectorAll('.modal-img');
    var tabs = gal.querySelectorAll('.modal-tab');
    tabs.forEach(function (btn) {
      btn.addEventListener('click', function () {
        var idx = parseInt(btn.getAttribute('data-slide') || '0', 10);
        imgs.forEach(function (im, i) { im.classList.toggle('is-active', i === idx); });
        tabs.forEach(function (b, i) {
          var on = i === idx;
          b.classList.toggle('is-active', on);
          b.setAttribute('aria-pressed', on ? 'true' : 'false');
        });
      });
    });
  });

  /* ------------------------------------------------------------------------
     9. Copy Email Button (handwritten feedback)
     ------------------------------------------------------------------------ */
  var copyBtn = document.querySelector('.copy-btn');
  var copyToast = document.getElementById('copy-toast');
  if (copyBtn) {
    var timer = null;
    copyBtn.addEventListener('click', function () {
      var email = copyBtn.getAttribute('data-copy') || '';
      var label = copyBtn.getAttribute('data-label') || 'Copy';
      var copied = copyBtn.getAttribute('data-copied') || 'Copied!';
      var textEl = copyBtn.querySelector('.copy-text');

      var done = function () {
        if (textEl) textEl.textContent = copied;
        if (copyToast) copyToast.textContent = copied + ' (' + email + ')';
        clearTimeout(timer);
        timer = setTimeout(function () {
          if (textEl) textEl.textContent = label;
          if (copyToast) copyToast.textContent = '';
        }, 2400);
      };

      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(email).then(done).catch(done);
      } else {
        var ta = document.createElement('textarea');
        ta.value = email;
        ta.style.position = 'fixed';
        ta.style.opacity = '0';
        document.body.appendChild(ta);
        ta.select();
        try { document.execCommand('copy'); } catch (_) { /* ignore */ }
        document.body.removeChild(ta);
        done();
      }
    });
  }

  /* ------------------------------------------------------------------------
     10. Desktop Pointer Effects (Hero Parallax + Red Dot Cursor)
     ------------------------------------------------------------------------ */
  if (finePointer && !reduceMotion) {
    var hero = document.querySelector('[data-hero]');
    var layers = hero ? hero.querySelectorAll('[data-parallax]') : [];
    if (hero && layers.length) {
      var hx = 0, hy = 0, hRaf = 0;
      var renderParallax = function () {
        layers.forEach(function (el) {
          var depth = parseFloat(el.getAttribute('data-parallax') || '8');
          var baseR = el.style.getPropertyValue('--r') || '0deg';
          el.style.transform = 'translate3d(' + (-hx * depth).toFixed(1) + 'px,' + (-hy * depth).toFixed(1) + 'px,0) rotate(' + baseR + ')';
        });
        hRaf = 0;
      };
      hero.addEventListener('pointermove', function (e) {
        var r = hero.getBoundingClientRect();
        hx = (e.clientX - r.left) / r.width - 0.5;
        hy = (e.clientY - r.top) / r.height - 0.5;
        if (!hRaf) hRaf = requestAnimationFrame(renderParallax);
      }, { passive: true });
      hero.addEventListener('pointerleave', function () {
        hx = 0; hy = 0;
        if (!hRaf) hRaf = requestAnimationFrame(renderParallax);
      });
    }

    var dot = document.querySelector('.cursor-dot');
    if (dot) {
      var mx = -100, my = -100, cx = -100, cy = -100, cRaf = 0;
      var renderDot = function () {
        cx += (mx - cx) * 0.22;
        cy += (my - cy) * 0.22;
        dot.style.transform = 'translate3d(' + cx.toFixed(1) + 'px,' + cy.toFixed(1) + 'px,0)';
        if (Math.abs(mx - cx) > 0.2 || Math.abs(my - cy) > 0.2) {
          cRaf = requestAnimationFrame(renderDot);
        } else {
          cRaf = 0;
        }
      };
      document.addEventListener('pointermove', function (e) {
        mx = e.clientX; my = e.clientY;
        document.documentElement.classList.add('cursor-active');
        if (!cRaf) cRaf = requestAnimationFrame(renderDot);
      }, { passive: true });
      document.addEventListener('pointerleave', function () {
        document.documentElement.classList.remove('cursor-active');
      });
      document.addEventListener('pointerover', function (e) {
        document.documentElement.classList.toggle('cursor-hover', Boolean(e.target.closest('a, button')));
      });
    }
  }
})();
