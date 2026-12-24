/* Ticks on the papeles checklists, saved only on this device; and a note when the page is available offline. */
(function () {
  var KEY = 'bantay-papeles-v1', store = {}, box = document.getElementById('lists');
  try { store = JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch (e) {}
  function save() { try { localStorage.setItem(KEY, JSON.stringify(store)); } catch (e) {} }
  if (box) {
    var all = [].slice.call(box.querySelectorAll('input[data-k]'));
    var count = function () {
      [].forEach.call(box.querySelectorAll('.plist'), function (s) {
        var d = s.querySelectorAll('input:checked').length, t = s.querySelectorAll('input').length;
        s.querySelector('.cnt').textContent = d ? box.dataset.done.replace('{d}', d).replace('{t}', t) : '';
      });
    };
    all.forEach(function (b) {
      b.checked = !!store[b.dataset.k];
      b.addEventListener('change', function () {
        if (b.checked) store[b.dataset.k] = 1; else delete store[b.dataset.k];
        save(); count();
      });
    });
    document.getElementById('preset').addEventListener('click', function () {
      all.forEach(function (b) { b.checked = false; delete store[b.dataset.k]; }); save(); count();
    });
    document.getElementById('pprint').addEventListener('click', function () { window.print(); });
    count();

    /* "Alin ka rito?": show only the chosen checklist. All of them show until someone picks. */
    var pk = document.getElementById('ppick');
    if (pk) {
      var chips = [].slice.call(pk.querySelectorAll('[data-list]')), slot = 'pick:' + location.pathname.split('/').pop();
      var show = function (id) {
        [].forEach.call(box.querySelectorAll('.plist'), function (s) { s.hidden = !!id && s.id !== id; });
        chips.forEach(function (c) { c.setAttribute('aria-pressed', c.dataset.list === id ? 'true' : 'false'); });
      };
      var known = function (id) { return chips.some(function (c) { return id && c.dataset.list === id; }); };
      chips.forEach(function (c) {
        c.addEventListener('click', function () {
          var id = c.dataset.list; show(id);
          if (id) store[slot] = id; else delete store[slot];
          save();
        });
      });
      var fromHash = function () { var h = location.hash.slice(1); if (known(h)) { show(h); return true; } return false; };
      pk.hidden = false;
      if (!fromHash()) show(known(store[slot]) ? store[slot] : '');
      window.addEventListener('hashchange', fromHash);
    }
  }

  var sh = document.getElementById('pshare');
  if (sh && (navigator.share || navigator.clipboard)) {
    var label = sh.textContent;
    sh.hidden = false;
    sh.addEventListener('click', function () {
      if (navigator.share) { navigator.share({ title: document.title, url: sh.dataset.url }).catch(function () {}); return; }
      navigator.clipboard.writeText(sh.dataset.url).then(function () {
        sh.textContent = sh.dataset.copied; setTimeout(function () { sh.textContent = label; }, 2500);
      }).catch(function () {});
    });
  }
  var note = document.getElementById('offline');
  if (note && 'caches' in window && 'serviceWorker' in navigator) {
    var tries = 0, look = function () {
      if (!navigator.serviceWorker.controller) { if (tries++ < 10) setTimeout(look, 1500); return; }
      caches.match(location.pathname).then(function (r) {
        if (r) note.hidden = false; else if (tries++ < 10) setTimeout(look, 1500);
      }).catch(function () {});
    };
    look();
  }
})();
