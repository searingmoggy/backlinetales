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
