// Backline Tales — filtri per i pass (Chi sono) e per la cassetta degli attrezzi
document.querySelectorAll('[data-filtro]').forEach(function (gruppo) {
  var bersaglio = document.getElementById(gruppo.getAttribute('data-filtro'));
  if (!bersaglio) return;
  var bottoni = gruppo.querySelectorAll('button[data-valore]');
  bottoni.forEach(function (b) {
    b.addEventListener('click', function () {
      var v = b.getAttribute('data-valore');
      bottoni.forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
      bersaglio.querySelectorAll('[data-cat]').forEach(function (el) {
        el.hidden = !(v === 'tutti' || el.getAttribute('data-cat').split(' ').indexOf(v) !== -1);
      });
    });
  });
});

// Condivisione: Instagram non ha un link di condivisione dal web, quindi
// sul telefono si apre il menu di sistema (dove c'è Instagram), altrove si copia il link.
document.querySelectorAll('.condividi').forEach(function (box) {
  var url = box.dataset.url, title = box.dataset.title, esito = box.querySelector('.esito');
  var nativa = box.querySelector('[data-azione="nativa"]');
  var puoi = !!navigator.share;
  if (puoi) nativa.hidden = false;
  function copia(msg) {
    var fatto = function () { esito.textContent = msg; };
    if (navigator.clipboard) navigator.clipboard.writeText(url).then(fatto, function () { esito.textContent = url; });
    else esito.textContent = url;
  }
  function condividi(fallback) {
    navigator.share({ title: title, url: url }).catch(function (e) { if (e && e.name !== 'AbortError') copia(fallback); });
  }
  box.addEventListener('click', function (e) {
    var b = e.target.closest('[data-azione]'); if (!b) return;
    var a = b.dataset.azione;
    if (a === 'ig') { puoi && matchMedia('(pointer:coarse)').matches ? condividi(box.dataset.ig) : copia(box.dataset.ig); }
    else if (a === 'nativa') condividi(box.dataset.ok);
    else copia(box.dataset.ok);
  });
});
