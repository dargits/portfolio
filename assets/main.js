/* ==========================================================================
   Portfolio v3 — Vanilla JS interactions & purposeful animations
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
     2. Mobile Menu (accessible)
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
     3. Header Auto-Hide, Scroll Progress Bar, Back-to-Top, Timeline Fill
     ------------------------------------------------------------------------ */
  var header = document.getElementById('site-header');
  var progressBar = document.querySelector('.scroll-progress-bar');
  var topBtn = document.querySelector('.top');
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
      header.classList.toggle('is-scrolled', y > 24);
      var menuOpen = menu && menu.classList.contains('open');
      var focusInHeader = header.contains(document.activeElement);
      if (y > 140 && y > lastY + 6 && !menuOpen && !focusInHeader) {
        header.classList.add('is-hidden');
      } else if (y < lastY - 4 || y <= 80) {
        header.classList.remove('is-hidden');
      }
    }

    if (topBtn) {
      topBtn.classList.toggle('show', y > 560);
    }

    if (timeline && timelineFill && !reduceMotion) {
      var rect = timeline.getBoundingClientRect();
      var vh = window.innerHeight;
      var progress = (vh * 0.72 - rect.top) / Math.max(1, rect.height);
      var clamped = Math.min(1, Math.max(0, progress));
      timelineFill.style.transform = 'scaleY(' + clamped.toFixed(4) + ')';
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

  if (topBtn) {
    topBtn.addEventListener('click', function () {
      window.scrollTo({ top: 0, behavior: reduceMotion ? 'auto' : 'smooth' });
      var h1 = document.querySelector('h1');
      if (h1) {
        h1.setAttribute('tabindex', '-1');
        h1.focus({ preventScroll: true });
      }
    });
  }

  /* ------------------------------------------------------------------------
     4. Active Navigation Link Tracking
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
    }, { rootMargin: '-35% 0px -55% 0px' });
    sections.forEach(function (sec) { navIo.observe(sec); });
  }

  /* ------------------------------------------------------------------------
     5. Hero Rotating Role
     ------------------------------------------------------------------------ */
  var rotator = document.querySelector('.role-rotator');
  if (rotator && !reduceMotion) {
    try {
      var roles = JSON.parse(rotator.getAttribute('data-roles') || '[]');
      if (roles.length > 1) {
        var rIdx = 0;
        var swapRole = function () {
          if (document.hidden) return;
          rotator.classList.add('is-swapping');
          setTimeout(function () {
            rIdx = (rIdx + 1) % roles.length;
            rotator.textContent = roles[rIdx];
            rotator.classList.remove('is-swapping');
          }, 260);
        };
        setInterval(swapRole, 3200);
      }
    } catch (_) { /* ignore */ }
  }

  /* ------------------------------------------------------------------------
     6. Scroll Reveal + Metric Count-Up + Terminal Typing
     ------------------------------------------------------------------------ */
  var animateCount = function (el) {
    var target = parseFloat(el.getAttribute('data-count'));
    if (isNaN(target)) return;
    var dec = parseInt(el.getAttribute('data-dec') || '0', 10);
    var suffix = el.getAttribute('data-suffix') || '';
    var start = performance.now();
    var dur = 900;

    var step = function (now) {
      var t = Math.min(1, (now - start) / dur);
      var eased = 1 - Math.pow(1 - t, 3);
      var val = (target * eased).toFixed(dec);
      el.textContent = val + suffix;
      if (t < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  };

  var playTerminal = function (term) {
    if (term.classList.contains('is-typed')) return;
    var cmdEl = term.querySelector('[data-term-cmd]');
    var lines = term.querySelectorAll('[data-term-line]');
    var fullCmd = cmdEl ? cmdEl.textContent : '';

    if (reduceMotion || !cmdEl) {
      term.classList.add('is-typed');
      return;
    }

    cmdEl.textContent = '';
    var c = 0;
    var typeChar = function () {
      c += 1;
      cmdEl.textContent = fullCmd.slice(0, c);
      if (c < fullCmd.length) {
        setTimeout(typeChar, 34);
      } else {
        term.classList.add('is-typed');
        lines.forEach(function (line, i) {
          line.style.transitionDelay = (i * 140) + 'ms';
        });
      }
    };
    typeChar();
  };

  var reveals = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && !reduceMotion) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        var el = en.target;
        var delay = parseInt(el.getAttribute('data-delay') || '0', 10);
        if (delay) el.style.transitionDelay = delay + 'ms';
        el.classList.add('in');

        var counter = el.querySelector('[data-count]');
        if (counter) setTimeout(function () { animateCount(counter); }, delay);

        if (el.hasAttribute('data-terminal')) playTerminal(el);
        io.unobserve(el);
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.05 });

    reveals.forEach(function (el) { io.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add('in'); });
    document.querySelectorAll('[data-terminal]').forEach(function (t) { t.classList.add('is-typed'); });
  }

  /* ------------------------------------------------------------------------
     7. Project Screenshot Galleries (interactive + auto-cycle on view)
     ------------------------------------------------------------------------ */
  document.querySelectorAll('.project-media').forEach(function (wrap) {
    var imgs = wrap.querySelectorAll('.gallery-img');
    var tabs = wrap.querySelectorAll('.gallery-tab');
    if (imgs.length < 2) return;

    var activeIdx = 0;
    var paused = false;
    var timer = null;

    var setSlide = function (idx) {
      activeIdx = idx;
      imgs.forEach(function (im, i) { im.classList.toggle('is-active', i === idx); });
      tabs.forEach(function (btn, i) {
        var on = i === idx;
        btn.classList.toggle('is-active', on);
        btn.setAttribute('aria-pressed', on ? 'true' : 'false');
      });
    };

    tabs.forEach(function (btn) {
      btn.addEventListener('click', function () {
        paused = true;
        setSlide(parseInt(btn.getAttribute('data-slide') || '0', 10));
      });
    });

    wrap.addEventListener('mouseenter', function () { paused = true; });
    wrap.addEventListener('mouseleave', function () { paused = false; });

    if (!reduceMotion && 'IntersectionObserver' in window) {
      var gIo = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) {
          if (en.isIntersecting) {
            if (!timer) {
              timer = setInterval(function () {
                if (!paused && !document.hidden) {
                  setSlide((activeIdx + 1) % imgs.length);
                }
              }, 5200);
            }
          } else if (timer) {
            clearInterval(timer);
            timer = null;
          }
        });
      }, { threshold: 0.25 });
      gIo.observe(wrap);
    }
  });

  /* Lightbox for crisp full-size screenshot preview */
  var lightbox = document.getElementById('lightbox');
  if (lightbox) {
    var lbImg = lightbox.querySelector('.lightbox-img');
    var lbCap = lightbox.querySelector('.lightbox-cap');
    var lbClose = lightbox.querySelector('.lightbox-close');
    var lastFocus = null;

    var closeLightbox = function () {
      lightbox.hidden = true;
      document.body.style.overflow = '';
      if (lastFocus) lastFocus.focus();
    };

    document.querySelectorAll('[data-gallery]').forEach(function (stage) {
      stage.addEventListener('click', function () {
        var active = stage.querySelector('.gallery-img.is-active') || stage.querySelector('.gallery-img');
        if (!active || !lbImg) return;
        lastFocus = document.activeElement;
        lbImg.src = active.currentSrc || active.src;
        lbImg.alt = active.alt || '';
        if (lbCap) lbCap.textContent = active.alt || '';
        lightbox.hidden = false;
        document.body.style.overflow = 'hidden';
        if (lbClose) lbClose.focus();
      });
    });

    if (lbClose) lbClose.addEventListener('click', closeLightbox);
    lightbox.addEventListener('click', function (e) {
      if (e.target === lightbox) closeLightbox();
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && !lightbox.hidden) closeLightbox();
    });
  }

  /* ------------------------------------------------------------------------
     8. Copy Email Button
     ------------------------------------------------------------------------ */
  var copyBtn = document.querySelector('.copy-btn');
  var copyLive = document.getElementById('copy-live');
  if (copyBtn) {
    var copyTimer = null;
    copyBtn.addEventListener('click', function () {
      var email = copyBtn.getAttribute('data-copy') || '';
      var label = copyBtn.getAttribute('data-label') || 'Copy';
      var copiedLabel = copyBtn.getAttribute('data-copied') || 'Copied';
      var textEl = copyBtn.querySelector('.copy-text');

      var done = function () {
        copyBtn.classList.add('is-copied');
        if (textEl) textEl.textContent = copiedLabel;
        if (copyLive) copyLive.textContent = copiedLabel + ': ' + email;
        clearTimeout(copyTimer);
        copyTimer = setTimeout(function () {
          copyBtn.classList.remove('is-copied');
          if (textEl) textEl.textContent = label;
        }, 2200);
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
     9. Pointer-Only Micro-Interactions (Spotlight, Tilt, Magnetic, Cursor)
     ------------------------------------------------------------------------ */
  if (finePointer && !reduceMotion) {
    /* Card spotlight */
    document.querySelectorAll('.card').forEach(function (card) {
      card.addEventListener('pointermove', function (e) {
        var r = card.getBoundingClientRect();
        card.style.setProperty('--mx', (e.clientX - r.left) + 'px');
        card.style.setProperty('--my', (e.clientY - r.top) + 'px');
      }, { passive: true });
    });

    /* Subtle 3D tilt */
    document.querySelectorAll('[data-tilt]').forEach(function (el) {
      var raf = 0;
      el.addEventListener('pointermove', function (e) {
        if (raf) return;
        raf = requestAnimationFrame(function () {
          var r = el.getBoundingClientRect();
          var x = (e.clientX - r.left) / r.width - 0.5;
          var y = (e.clientY - r.top) / r.height - 0.5;
          el.style.transform = 'perspective(900px) rotateX(' + (-y * 5).toFixed(2) + 'deg) rotateY(' + (x * 5).toFixed(2) + 'deg)';
          raf = 0;
        });
      }, { passive: true });
      el.addEventListener('pointerleave', function () {
        el.style.transform = '';
      });
    });

    /* Magnetic CTA buttons */
    document.querySelectorAll('[data-magnetic]').forEach(function (btn) {
      btn.addEventListener('pointermove', function (e) {
        var r = btn.getBoundingClientRect();
        var dx = (e.clientX - (r.left + r.width / 2)) * 0.18;
        var dy = (e.clientY - (r.top + r.height / 2)) * 0.22;
        btn.style.transform = 'translate3d(' + dx.toFixed(1) + 'px,' + dy.toFixed(1) + 'px,0)';
      }, { passive: true });
      btn.addEventListener('pointerleave', function () {
        btn.style.transform = '';
      });
    });

    /* Custom Cursor */
    var dot = document.querySelector('.cursor-dot');
    var ring = document.querySelector('.cursor-ring');
    if (dot && ring) {
      var mx = -100, my = -100, rx = -100, ry = -100;
      var cursorRaf = 0;

      var renderCursor = function () {
        rx += (mx - rx) * 0.18;
        ry += (my - ry) * 0.18;
        dot.style.transform = 'translate3d(' + mx + 'px,' + my + 'px,0)';
        ring.style.transform = 'translate3d(' + rx.toFixed(1) + 'px,' + ry.toFixed(1) + 'px,0)';
        if (Math.abs(mx - rx) > 0.2 || Math.abs(my - ry) > 0.2) {
          cursorRaf = requestAnimationFrame(renderCursor);
        } else {
          cursorRaf = 0;
        }
      };

      document.addEventListener('pointermove', function (e) {
        mx = e.clientX;
        my = e.clientY;
        document.documentElement.classList.add('cursor-active');
        if (!cursorRaf) cursorRaf = requestAnimationFrame(renderCursor);
      }, { passive: true });

      document.addEventListener('pointerleave', function () {
        document.documentElement.classList.remove('cursor-active');
      });

      document.addEventListener('pointerover', function (e) {
        var interactive = e.target.closest('a, button, [data-tilt]');
        document.documentElement.classList.toggle('cursor-hover', Boolean(interactive));
      });
    }
  }

  /* ------------------------------------------------------------------------
     10. Subtle Interactive Dot-Grid Canvas (pauses when tab hidden)
     ------------------------------------------------------------------------ */
  var canvas = document.querySelector('.bg-canvas');
  if (canvas && !reduceMotion) {
    var ctx = canvas.getContext('2d');
    var w = 0, h = 0, dpr = Math.min(window.devicePixelRatio || 1, 2);
    var ptr = { x: -999, y: -999 };
    var nodes = [];
    var animId = 0;

    var initCanvas = function () {
      w = window.innerWidth;
      h = window.innerHeight;
      canvas.width = Math.floor(w * dpr);
      canvas.height = Math.floor(h * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);

      var count = w < 640 ? 22 : 42;
      nodes = [];
      for (var i = 0; i < count; i++) {
        nodes.push({
          x: Math.random() * w,
          y: Math.random() * h,
          vx: (Math.random() - 0.5) * 0.28,
          vy: (Math.random() - 0.5) * 0.28,
          r: Math.random() * 1.4 + 0.8
        });
      }
    };

    var draw = function () {
      if (document.hidden) {
        animId = 0;
        return;
      }
      ctx.clearRect(0, 0, w, h);

      for (var i = 0; i < nodes.length; i++) {
        var n = nodes[i];
        n.x += n.vx;
        n.y += n.vy;
        if (n.x < 0 || n.x > w) n.vx *= -1;
        if (n.y < 0 || n.y > h) n.vy *= -1;

        var dx = ptr.x - n.x;
        var dy = ptr.y - n.y;
        var dist = Math.hypot(dx, dy);
        if (finePointer && dist < 140 && dist > 1) {
          n.x -= (dx / dist) * 0.35;
          n.y -= (dy / dist) * 0.35;
        }

        ctx.beginPath();
        ctx.arc(n.x, n.y, n.r, 0, Math.PI * 2);
        ctx.fillStyle = 'rgba(129, 140, 248, 0.38)';
        ctx.fill();

        for (var j = i + 1; j < nodes.length; j++) {
          var m = nodes[j];
          var d = Math.hypot(n.x - m.x, n.y - m.y);
          if (d < 130) {
            ctx.beginPath();
            ctx.moveTo(n.x, n.y);
            ctx.lineTo(m.x, m.y);
            ctx.strokeStyle = 'rgba(34, 211, 238, ' + ((1 - d / 130) * 0.12).toFixed(3) + ')';
            ctx.lineWidth = 0.8;
            ctx.stroke();
          }
        }
      }
      animId = requestAnimationFrame(draw);
    };

    var startCanvas = function () {
      if (!animId && !document.hidden) animId = requestAnimationFrame(draw);
    };

    var stopCanvas = function () {
      if (animId) {
        cancelAnimationFrame(animId);
        animId = 0;
      }
    };

    initCanvas();
    startCanvas();

    var resizeTimer = null;
    window.addEventListener('resize', function () {
      clearTimeout(resizeTimer);
      resizeTimer = setTimeout(initCanvas, 180);
    }, { passive: true });

    if (finePointer) {
      window.addEventListener('pointermove', function (e) {
        ptr.x = e.clientX;
        ptr.y = e.clientY;
      }, { passive: true });
      window.addEventListener('pointerleave', function () {
        ptr.x = -999;
        ptr.y = -999;
      });
    }

    document.addEventListener('visibilitychange', function () {
      if (document.hidden) stopCanvas();
      else startCanvas();
    });
  }
})();
