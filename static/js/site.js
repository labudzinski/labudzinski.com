(function () {
  'use strict';
  var root = document.documentElement;
  var english = root.lang === 'en';
  var media = window.matchMedia('(prefers-color-scheme: dark)');
  var buttons = document.querySelectorAll('[data-theme-choice]');

  function resolvedTheme() {
    var choice = root.dataset.theme || 'auto';
    return choice === 'auto' ? (media.matches ? 'dark' : 'light') : choice;
  }

  function updateTheme() {
    var choice = root.dataset.theme || 'auto';
    var theme = resolvedTheme();
    buttons.forEach(function (button) {
      button.setAttribute('aria-pressed', String(button.dataset.themeChoice === choice));
    });
    var meta = document.querySelector('meta[name="theme-color"]');
    if (meta) meta.content = theme === 'dark' ? '#14181f' : '#f4f3f0';
    document.querySelectorAll('[data-giscus] script').forEach(function (script) {
      script.dataset.theme = theme;
    });
    var frame = document.querySelector('iframe.giscus-frame');
    if (frame && frame.contentWindow) {
      frame.contentWindow.postMessage({ giscus: { setConfig: { theme: theme } } }, 'https://giscus.app');
    }
  }

  buttons.forEach(function (button) {
    button.addEventListener('click', function () {
      root.dataset.theme = button.dataset.themeChoice;
      try { localStorage.setItem('blog-theme', button.dataset.themeChoice); } catch (_) {}
      updateTheme();
    });
  });
  media.addEventListener('change', updateTheme);
  window.addEventListener('storage', function (event) {
    if (event.key !== 'blog-theme' && event.key !== null) return;
    var choice = event.newValue;
    root.dataset.theme = ['light', 'dark', 'auto'].includes(choice) ? choice : 'auto';
    updateTheme();
  });
  updateTheme();

  var header = document.querySelector('.masthead');
  if (header) {
    var toggle = header.querySelector('.menu-toggle');
    var nav = header.querySelector('#site-navigation');
    var search = header.querySelector('.nav-search');
    var input = header.querySelector('input[type="search"]');
    var mobile = window.matchMedia('(max-width: 720px)');
    var active, hoverTimer;

    function panel(button) {
      return document.getElementById(button.getAttribute('aria-controls'));
    }
    function closePanel() {
      clearTimeout(hoverTimer);
      if (!active) return;
      if (active === search) search.setAttribute('aria-label', (english ? 'Search this site' : 'Szukaj w serwisie'));
      panel(active).hidden = true;
      active.setAttribute('aria-expanded', 'false');
      active = null;
    }
    function setMenu(open) {
      closePanel();
      nav.classList.toggle('is-open', open);
      toggle.setAttribute('aria-expanded', String(open));
      toggle.setAttribute('aria-label', english ? (open ? 'Close menu' : 'Open menu') : (open ? 'Zamknij menu' : 'Otwórz menu'));
    }
    function closeMenu() { setMenu(false); }
    function openPanel(button) {
      closePanel();
      if (button === search) closeMenu();
      active = button;
      panel(button).hidden = false;
      button.setAttribute('aria-expanded', 'true');
      if (button === search) {
        search.setAttribute('aria-label', (english ? 'Close search' : 'Zamknij wyszukiwarkę'));
        input.focus();
      }
      else if (mobile.matches) panel(button).querySelector('.nav-back').focus();
    }
    toggle.addEventListener('click', function () {
      setMenu(!nav.classList.contains('is-open'));
      if (nav.classList.contains('is-open')) nav.querySelector('a').focus();
    });
    header.querySelectorAll('.nav-expand, .nav-search').forEach(function (button) {
      button.addEventListener('click', function () {
        if (button === active) closePanel();
        else openPanel(button);
      });
    });
    nav.querySelectorAll('.site-nav__item').forEach(function (item) {
      var button = item.querySelector('button');
      item.querySelector('.nav-back').addEventListener('click', function () {
        closePanel();
        button.focus();
      });
      item.addEventListener('pointerenter', function (event) {
        if (mobile.matches || event.pointerType !== 'mouse' || active === search ||
            (active && panel(active).contains(document.activeElement))) return;
        clearTimeout(hoverTimer);
        hoverTimer = setTimeout(function () { openPanel(button); }, 140);
      });
      item.addEventListener('pointerleave', function () { clearTimeout(hoverTimer); });
      item.addEventListener('keydown', function (event) {
        if (event.key !== 'ArrowDown' || event.target.closest('.nav-panel')) return;
        event.preventDefault();
        openPanel(button);
        panel(button).querySelector('a').focus();
      });
    });
    header.querySelector('.masthead__inner').addEventListener('pointerleave', function (event) {
      if (!mobile.matches && event.pointerType === 'mouse' && active && active !== search &&
          !panel(active).contains(document.activeElement)) closePanel();
    });
    header.addEventListener('click', function (event) {
      if (event.target === header || event.target.closest('a')) closeMenu();
    });
    document.addEventListener('pointerdown', function (event) {
      if (!header.contains(event.target)) closeMenu();
    });
    document.addEventListener('focusin', function (event) {
      if (!header.contains(event.target)) closeMenu();
      else if (active && active !== search && !active.parentElement.contains(event.target)) closePanel();
      else if (active === search && event.target !== search && !panel(search).contains(event.target)) closePanel();
    });
    document.addEventListener('keydown', function (event) {
      if (event.key !== 'Escape') return;
      if (active) {
        var trigger = active;
        closePanel();
        trigger.focus();
      } else if (nav.classList.contains('is-open')) {
        closeMenu();
        toggle.focus();
      }
    });
    mobile.addEventListener('change', closeMenu);
    document.querySelectorAll('.footer-toggle').forEach(function (button) {
      button.addEventListener('click', function () {
        button.setAttribute('aria-expanded', String(button.getAttribute('aria-expanded') !== 'true'));
      });
    });
    root.dataset.menuReady = '1';

    var results = panel(search).querySelector('.search-results');
    var statusText = panel(search).querySelector('[role=status]');
    var shortcuts = Array.from(results.children);
    var indexPromise;
    function normalize(value) {
      return value.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/ł/g, 'l');
    }
    input.addEventListener('input', async function () {
      var query = normalize(input.value.trim());
      if (!query) {
        results.replaceChildren(...shortcuts);
        statusText.textContent = (english ? 'Quick links' : 'Szybkie linki');
        return;
      }
      try {
        if (!indexPromise) indexPromise = fetch(input.dataset.index).then(function (response) {
          if (!response.ok) throw Error('Search index unavailable');
          return response.json();
        });
        var items = await indexPromise;
        if (query !== normalize(input.value.trim())) return;
        var words = query.split(/\s+/);
        var matches = items.filter(function (item) {
          var text = normalize(item.title + ' ' + (item.terms || ''));
          return words.every(function (word) { return text.includes(word); });
        });
        statusText.textContent = matches.length ? (english ? 'Results: ' : 'Liczba wyników: ') + matches.length : (english ? 'No results. Try a different search.' : 'Brak wyników. Spróbuj innego hasła.');
        results.replaceChildren();
        matches.forEach(function (item) {
          var link = document.createElement('a');
          link.href = item.url;
          link.textContent = item.title;
          results.appendChild(link);
        });
      } catch (_) {
        indexPromise = null;
        statusText.textContent = (english ? 'Search is temporarily unavailable.' : 'Wyszukiwarka jest chwilowo niedostępna.');
        results.replaceChildren(...shortcuts);
      }
    });
  }

  /* Measure the article body rather than the comments or signature below it. */
  var progress = document.querySelector('.reading-progress');
  var readingContent = document.querySelector('[data-reading-content]');
  if (progress && readingContent) {
    var scheduled = false;
    function updateReadingProgress() {
      scheduled = false;
      var rect = readingContent.getBoundingClientRect();
      var headerHeight = document.querySelector('.masthead').getBoundingClientRect().height;
      var viewportHeight = window.innerHeight - headerHeight;
      var length = rect.height - viewportHeight;
      progress.value = length > 0 ? Math.max(0, Math.min(100, (headerHeight - rect.top) / length * 100)) : (rect.bottom <= window.innerHeight ? 100 : 0);
    }
    function scheduleReadingProgress() {
      if (scheduled) return;
      scheduled = true;
      window.requestAnimationFrame(updateReadingProgress);
    }
    window.addEventListener('scroll', scheduleReadingProgress, { passive: true });
    window.addEventListener('resize', scheduleReadingProgress);
    window.addEventListener('load', scheduleReadingProgress);
    if (document.fonts) document.fonts.ready.then(scheduleReadingProgress);
    updateReadingProgress();
  }

  /* Supply the initial theme before Giscus loads, then sync its iframe above. */
  document.querySelectorAll('[data-giscus]').forEach(function (container) {
    var observer = new MutationObserver(function () {
      var frame = container.querySelector('iframe.giscus-frame');
      if (!frame) return;
      frame.addEventListener('load', updateTheme);
      updateTheme();
      observer.disconnect();
    });
    observer.observe(container, { childList: true, subtree: true });
    var script = document.createElement('script');
    Array.from(container.attributes).forEach(function (attribute) {
      if (attribute.name.startsWith('data-') && attribute.name !== 'data-giscus') {
        script.setAttribute(attribute.name, attribute.value);
      }
    });
    script.dataset.theme = resolvedTheme();
    script.src = 'https://giscus.app/client.js';
    script.crossOrigin = 'anonymous';
    script.async = true;
    container.appendChild(script);
  });
})();
