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
