/**
 * static/js/terminal.js
 * ----------------------
 * Animación de "terminal escribiendo". Las líneas a mostrar
 * (TERMINAL_LINES) ya no están quemadas aquí: vienen inyectadas
 * desde el modelo (models/portfolio_data.py) a través del template
 * base.html, así que si cambias el guion en el modelo, este script
 * no necesita tocarse.
 */
(function () {
  const body = document.getElementById('term-body');
  const lines = typeof TERMINAL_LINES !== 'undefined' ? TERMINAL_LINES : [];
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function renderStatic() {
    body.innerHTML = '';
    lines.forEach((l) => {
      const row = document.createElement('div');
      row.className = 'terminal-line';
      if (l.type === 'cmd') {
        row.innerHTML =
          '<span class="prompt">piter@portfolio:~$</span><span class="cmd">' + l.text + '</span>';
      } else {
        row.innerHTML = '<span class="out">' + l.text + '</span>';
      }
      body.appendChild(row);
    });
    appendCursorRow();
  }

  function appendCursorRow() {
    const cursorRow = document.createElement('div');
    cursorRow.className = 'terminal-line';
    cursorRow.innerHTML = '<span class="prompt">piter@portfolio:~$</span><span class="cursor"></span>';
    body.appendChild(cursorRow);
  }

  async function typeLine(el, text, speed) {
    for (let i = 0; i <= text.length; i++) {
      el.textContent = text.slice(0, i);
      await new Promise((r) => setTimeout(r, speed));
    }
  }

  async function playSequence() {
    for (const l of lines) {
      const row = document.createElement('div');
      row.className = 'terminal-line';
      const promptSpan = l.type === 'cmd' ? '<span class="prompt">piter@portfolio:~$</span>' : '';
      row.innerHTML = promptSpan + '<span class="' + (l.type === 'cmd' ? 'cmd' : 'out') + '"></span>';
      body.appendChild(row);
      const span = row.querySelector('span:last-child');
      if (l.type === 'cmd') {
        await typeLine(span, l.text, 38);
        await new Promise((r) => setTimeout(r, 260));
      } else {
        span.textContent = l.text;
        await new Promise((r) => setTimeout(r, 420));
      }
    }
    appendCursorRow();
  }

  if (!body) return;

  if (reduceMotion) {
    renderStatic();
  } else {
    playSequence();
  }
})();
