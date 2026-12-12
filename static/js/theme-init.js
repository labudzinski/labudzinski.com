/* Runs before styles paint; external script keeps the strict CSP intact. */
(function () {
  'use strict';
  var choice = 'auto';
  try { choice = localStorage.getItem('blog-theme') || 'auto'; } catch (_) {}
  if (!['light', 'dark', 'auto'].includes(choice)) choice = 'auto';
  document.documentElement.dataset.theme = choice;
  // Reserve the collapsed menu before first paint. If the deferred bundle
  // fails, restore the plain HTML navigation when parsing finishes.
  var root = document.documentElement;
  root.classList.add('js');
  document.addEventListener('DOMContentLoaded', function () {
    if (!root.dataset.menuReady) root.classList.remove('js');
  }, { once: true });
})();
