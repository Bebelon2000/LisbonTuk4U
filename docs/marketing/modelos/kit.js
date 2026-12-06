// Preenche o modelo a partir do URL: ?titulo=...&texto=...&foto=...&foco=50%25%2030%25
// Campo vazio (ex.: ?texto=) esconde o elemento. \n no texto faz mudança de linha.
// ?guias=1 mostra as zonas que o Instagram tapa (só para conferir, não exportar).
(function () {
  var p = new URLSearchParams(location.search);

  document.querySelectorAll('[data-campo]').forEach(function (el) {
    var k = el.getAttribute('data-campo');
    if (!p.has(k)) return;
    var v = p.get(k).replace(/\\n/g, '\n');
    if (v === '') { el.hidden = true; } else { el.textContent = v; }
  });

  var foto = document.querySelector('.foto');
  if (foto && p.has('foto')) foto.style.backgroundImage = 'url("' + p.get('foto') + '")';
  if (foto && p.has('foco')) foto.style.backgroundPosition = p.get('foco');

  if (p.get('guias') === '1') document.body.classList.add('com-guias');

  // Encolhe o texto até caber na altura máxima do CSS, sem descer do mínimo.
  // Mede a altura das linhas (offsetHeight) e não o scrollHeight: as serifadas
  // têm hastes que saem da linha e o scrollHeight dava sempre "não cabe".
  function ajustar(el) {
    var min = parseFloat(el.getAttribute('data-ajustar')) || 28;
    var cs = getComputedStyle(el);
    var limite = parseFloat(cs.maxHeight);
    if (!limite) return;
    var tam = parseFloat(cs.fontSize);
    el.style.maxHeight = 'none';
    while (el.offsetHeight > limite + 1 && tam > min) {
      tam -= 2;
      el.style.fontSize = tam + 'px';
    }
    el.style.maxHeight = '';
  }

  document.fonts.ready.then(function () {
    document.querySelectorAll('[data-ajustar]').forEach(ajustar);
    document.body.setAttribute('data-pronto', '1');
  });
})();
