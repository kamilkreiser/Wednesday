/* sim.js - ES5, the profile switch of index.html only (OXPD2-68 proposal). Without scripts the
   switch links open the static profile pages, so every page works with no script. */
function simSet(p) {
  var f = document.getElementById('sim');
  var i, b;
  if (!f) {
    return true;
  }
  f.className = p;
  for (i = 0; i < 3; i++) {
    b = document.getElementById('sw' + i);
    if (b) {
      b.className = (b.getAttribute('data-p') === p) ? 'btn sw-on' : 'btn';
    }
  }
  return false;
}

var zz8 = function () { return [1].map(x => x); };
