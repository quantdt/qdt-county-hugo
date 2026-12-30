/*
 * QDT County site script (Hugo version): the menu panel, the document filter and
 * the static search. No inline scripts: the Content Security Policy allows
 * scripts from the site only.
 */
(function () {
  'use strict';

  /* Menu panel: one button opens all the menu groups. */
  var toggle = document.querySelector('.qdt-menu-toggle');
  var panel = document.getElementById('qdt-menu-panel');
  if (toggle && panel) {
    toggle.addEventListener('click', function () {
      var open = toggle.getAttribute('aria-expanded') === 'true';
      toggle.setAttribute('aria-expanded', String(!open));
      panel.hidden = open;
      toggle.textContent = open ? 'Menu' : 'Close menu';
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') {
        toggle.click();
        toggle.focus();
      }
    });
  }

  /* Document filter: show the rows of one type of document. */
  document.querySelectorAll('[data-qdt-filter]').forEach(function (box) {
    var select = box.querySelector('select');
    var count = box.querySelector('[data-qdt-count]');
    var table = box.parentNode.querySelector('[data-qdt-rows]');
    if (!select || !table) { return; }
    function apply() {
      var n = 0;
      table.querySelectorAll('tbody tr').forEach(function (tr) {
        var show = !select.value || tr.getAttribute('data-type') === select.value;
        tr.hidden = !show;
        if (show) { n++; }
      });
      if (count) { count.textContent = n + (n === 1 ? ' document' : ' documents'); }
    }
    select.addEventListener('change', apply);
    apply();
  });

  /* Static search: Pagefind runs in the browser. The guard checks the entry first. */
  var results = document.getElementById('qdt-search-results');
  if (!results) { return; }
  var q = new URLSearchParams(window.location.search).get('q') || '';
  var refused = document.querySelector('.qdt-static-search .qdt-search-refused');
  if (q && window.qdtSearchGuard && window.qdtSearchGuard.check(q)) {
    if (refused) { refused.hidden = false; }
    return;
  }
  var input = document.getElementById('qdt-page-search');
  if (input) { input.value = q; }
  if (!q) { return; }
  var me = document.querySelector('script[data-pagefind-base]');
  var base = me ? me.getAttribute('data-pagefind-base') : '/pagefind/';
  import(base + 'pagefind.js').then(function (pagefind) {
    return pagefind.search(q);
  }).then(function (search) {
    return Promise.all(search.results.slice(0, 20).map(function (r) { return r.data(); }));
  }).then(function (items) {
    results.textContent = '';
    var h = document.createElement('h2');
    h.textContent = items.length + (items.length === 1 ? ' result' : ' results');
    results.appendChild(h);
    var ul = document.createElement('ul');
    ul.className = 'qdt-results';
    items.forEach(function (it) {
      var li = document.createElement('li');
      var a = document.createElement('a');
      a.href = it.url;
      a.textContent = (it.meta && it.meta.title) || it.url;
      var p = document.createElement('p');
      p.textContent = (it.excerpt || '').replace(/<[^>]*>/g, '');
      li.appendChild(a);
      li.appendChild(p);
      ul.appendChild(li);
    });
    results.appendChild(ul);
  }).catch(function () {
    results.textContent = 'The search is not available at this time.';
  });
})();
