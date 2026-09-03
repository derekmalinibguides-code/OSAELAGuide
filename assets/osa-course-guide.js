(function () {
  'use strict';

  var revealEls = document.querySelectorAll('.reveal');
  if (revealEls.length && window.IntersectionObserver) {
    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        entry.target.classList.add('is-visible');
        observer.unobserve(entry.target);
      });
    }, { threshold: 0.08, rootMargin: '0px 0px -24px 0px' });

    revealEls.forEach(function (el) { observer.observe(el); });
  } else if (revealEls.length) {
    revealEls.forEach(function (el) { el.classList.add('is-visible'); });
  }
})();

(function () {
  'use strict';

  if (!document.body.classList.contains('page-hub')) return;

  var note = document.getElementById('welcome-note');
  var dismiss = document.getElementById('welcome-note-dismiss');
  if (!note || !dismiss) return;

  var storageKey = 'osa-guide-welcome-seen';

  function hasSeen() {
    try {
      if (window.localStorage && localStorage.getItem(storageKey)) return true;
    } catch (err) { /* ignore */ }
    try {
      if (window.sessionStorage && sessionStorage.getItem(storageKey)) return true;
    } catch (err) { /* ignore */ }
    return false;
  }

  function markSeen() {
    try {
      if (window.localStorage) localStorage.setItem(storageKey, '1');
    } catch (err) {
      try {
        if (window.sessionStorage) sessionStorage.setItem(storageKey, '1');
      } catch (e) { /* ignore */ }
    }
  }

  if (hasSeen()) return;

  function openNote() {
    note.hidden = false;
    requestAnimationFrame(function () {
      note.classList.add('is-visible');
    });
  }

  function closeNote() {
    note.classList.remove('is-visible');
    markSeen();
    window.setTimeout(function () {
      note.hidden = true;
    }, 280);
  }

  dismiss.addEventListener('click', closeNote);

  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    note.hidden = false;
    note.classList.add('is-visible');
  } else {
    window.setTimeout(openNote, 700);
  }
})();

(function () {
  'use strict';

  var hero = document.querySelector('.hero--video');
  var video = document.querySelector('.hero-video');
  if (!hero || !video) return;

  var motionQuery = window.matchMedia('(prefers-reduced-motion: reduce)');

  function setStatic() {
    hero.classList.add('hero--static', 'hero--ended');
    video.pause();
  }

  function tryPlay() {
    if (hero.classList.contains('hero--static')) return;
    var playPromise = video.play();
    if (playPromise && typeof playPromise.catch === 'function') {
      playPromise.catch(function () {
        setStatic();
      });
    }
  }

  function onMotionChange(event) {
    if (event.matches) {
      setStatic();
    } else {
      hero.classList.remove('hero--static', 'hero--ended');
      tryPlay();
    }
  }

  if (motionQuery.matches) {
    setStatic();
  }

  if (typeof motionQuery.addEventListener === 'function') {
    motionQuery.addEventListener('change', onMotionChange);
  } else if (typeof motionQuery.addListener === 'function') {
    motionQuery.addListener(onMotionChange);
  }

  video.addEventListener('ended', function () {
    hero.classList.add('hero--ended');
  });

  video.addEventListener('loadeddata', tryPlay);
})();

(function () {
  'use strict';

  var toggle = document.getElementById('nav-toggle');
  var nav = document.getElementById('side-nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  var progress = document.getElementById('progress');
  if (progress) {
    function onScroll() {
      var doc = document.documentElement;
      var scrollTop = doc.scrollTop || document.body.scrollTop;
      var height = doc.scrollHeight - doc.clientHeight;
      progress.style.width = height > 0 ? (scrollTop / height * 100) + '%' : '0%';
    }
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }
})();

(function () {
  'use strict';

  if (!document.body.classList.contains('page-section')) return;

  var main = document.querySelector('.page-main');
  if (!main) return;

  function slugify(text) {
    return text
      .toLowerCase()
      .replace(/[^\w\s-]/g, '')
      .replace(/[\s_·]+/g, '-')
      .replace(/^-+|-+$/g, '')
      .slice(0, 56) || 'section';
  }

  function ensureColumns() {
    if (main.querySelector('.main-columns')) return main.querySelector('.main-content');

    var header = main.querySelector('.page-header');
    var columns = document.createElement('div');
    columns.className = 'main-columns';

    var content = document.createElement('div');
    content.className = 'main-content';

    var toc = document.createElement('aside');
    toc.className = 'page-toc';
    toc.setAttribute('aria-label', 'On this page');
    toc.innerHTML = '<div class="toc-label">On this page</div><nav class="toc-nav"></nav>';

    var node = header ? header.nextSibling : main.firstChild;
    while (node) {
      var next = node.nextSibling;
      if (node.nodeType === 1 || (node.nodeType === 3 && node.textContent.trim())) {
        content.appendChild(node);
      }
      node = next;
    }

    columns.appendChild(content);
    columns.appendChild(toc);
    main.appendChild(columns);
    return content;
  }

  var mainContent = ensureColumns();
  if (!mainContent) return;

  var tocNav = main.querySelector('.page-toc .toc-nav');
  if (!tocNav) return;

  var headings = mainContent.querySelectorAll('.content-block > h2.content-heading');
  if (!headings.length) {
    headings = mainContent.querySelectorAll('h2.content-heading');
  }

  var usedIds = {};
  var sections = [];

  headings.forEach(function (heading) {
    var label = heading.textContent.trim();
    if (!label) return;

    var section = heading.closest('.content-block') || heading.parentElement;
    var id = section && section.id;

    if (!id) {
      var base = slugify(label);
      var count = (usedIds[base] || 0) + 1;
      usedIds[base] = count;
      id = count === 1 ? base : base + '-' + count;
      if (section) section.id = id;
    }

    sections.push({ id: id, label: label });
  });

  if (sections.length < 2) {
    var pageToc = main.querySelector('.page-toc');
    if (pageToc) pageToc.style.display = 'none';
    return;
  }

  var maxItems = sections.length;
  sections.slice(0, maxItems).forEach(function (item) {
    var link = document.createElement('a');
    link.className = 'toc-link';
    link.href = '#' + item.id;
    link.textContent = item.label;
    tocNav.appendChild(link);
  });

  var tocLinks = tocNav.querySelectorAll('.toc-link');
  if (!tocLinks.length || !window.IntersectionObserver) return;

  var linkMap = {};
  tocLinks.forEach(function (link) {
    var href = link.getAttribute('href');
    if (href && href.charAt(0) === '#') {
      linkMap[href.slice(1)] = link;
    }
  });

  var headers = [];
  Object.keys(linkMap).forEach(function (id) {
    var el = document.getElementById(id);
    if (el) headers.push(el);
  });

  if (!headers.length) return;

  var activeId = null;
  var intersecting = {};

  function setActive(id) {
    if (id === activeId) return;
    activeId = id;
    tocLinks.forEach(function (l) { l.classList.remove('toc-active'); });
    if (id && linkMap[id]) linkMap[id].classList.add('toc-active');
  }

  function pickActive() {
    var winH = window.innerHeight;
    var best = null;
    var bestTop = Infinity;

    headers.forEach(function (el) {
      var id = el.id;
      var rect = el.getBoundingClientRect();
      if (intersecting[id] && rect.top < bestTop) {
        bestTop = rect.top;
        best = id;
      }
    });

    if (best) {
      setActive(best);
      return;
    }

    var lastAbove = null;
    headers.forEach(function (el) {
      if (el.getBoundingClientRect().top < winH * 0.5) {
        lastAbove = el.id;
      }
    });
    setActive(lastAbove || headers[0].id);
  }

  var observer = new IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      intersecting[entry.target.id] = entry.isIntersecting;
    });
    pickActive();
  }, { rootMargin: '0px 0px -55% 0px', threshold: 0 });

  headers.forEach(function (el) { observer.observe(el); });
  window.addEventListener('scroll', pickActive, { passive: true });
  pickActive();
})();
