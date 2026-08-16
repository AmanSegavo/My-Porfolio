document.addEventListener('DOMContentLoaded', () => {
  const inputGridEl = document.getElementById('input-grid-display');
  const outputGridEl = document.getElementById('output-grid-display');
  const solveBtn = document.getElementById('btn-solve-arc');
  const presetSelect = document.getElementById('preset-selector');
  const ruleExplanationEl = document.getElementById('rule-explanation');
  const stepsListEl = document.getElementById('reasoning-steps-list');
  const verifierBadge = document.getElementById('verifier-badge');
  const paletteContainer = document.getElementById('color-palette');

  let selectedColor = 1; // Blue by default
  let currentGrid = [
    [0, 2, 0, 0, 0, 1],
    [0, 0, 0, 0, 0, 0],
    [0, 2, 0, 4, 0, 0],
    [0, 0, 0, 0, 0, 1],
    [0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0]
  ];

  const presets = {
    gravity: {
      grid: [
        [0, 2, 0, 0, 0, 1],
        [0, 0, 0, 0, 0, 0],
        [0, 2, 0, 4, 0, 0],
        [0, 0, 0, 0, 0, 1],
        [0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0]
      ],
      op: 'gravity_down'
    },
    enclosed: {
      grid: [
        [0, 0, 0, 0, 0, 0],
        [0, 2, 2, 2, 2, 0],
        [0, 2, 0, 0, 2, 0],
        [0, 2, 0, 0, 2, 0],
        [0, 2, 2, 2, 2, 0],
        [0, 0, 0, 0, 0, 0]
      ],
      op: 'fill_enclosed'
    },
    symmetry: {
      grid: [
        [1, 0, 0, 0, 0, 0],
        [1, 2, 0, 0, 0, 0],
        [1, 2, 4, 0, 0, 0],
        [1, 2, 0, 0, 0, 0],
        [1, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0]
      ],
      op: 'horizontal_symmetry'
    },
    crop: {
      grid: [
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 6, 6, 6, 0, 0],
        [0, 0, 6, 4, 6, 0, 0],
        [0, 0, 6, 6, 6, 0, 0],
        [0, 0, 0, 0, 0, 0, 0]
      ],
      op: 'crop_max_object'
    }
  };

  // Build color palette
  if (paletteContainer) {
    paletteContainer.innerHTML = '';
    for (let c = 0; c <= 9; c++) {
      const p = document.createElement('div');
      p.className = 'grid-cell color-' + c;
      p.textContent = c;
      p.style.cursor = 'pointer';
      p.style.border = c === selectedColor ? '2px solid #ffffff' : '1px solid rgba(255,255,255,0.2)';
      p.addEventListener('click', () => {
        selectedColor = c;
        document.querySelectorAll('#color-palette .grid-cell').forEach(el => {
          el.style.border = '1px solid rgba(255,255,255,0.2)';
        });
        p.style.border = '2px solid #ffffff';
      });
      paletteContainer.appendChild(p);
    }
  }

  function renderGrid(gridData, containerEl, isInteractive = false) {
    if (!containerEl || !gridData || !gridData.length) return;
    containerEl.innerHTML = '';
    const h = gridData.length;
    const w = gridData[0].length;
    containerEl.style.gridTemplateColumns = 'repeat(' + w + ', 32px)';

    for (let r = 0; r < h; r++) {
      for (let c = 0; c < w; c++) {
        const val = gridData[r][c];
        const cell = document.createElement('div');
        cell.className = 'grid-cell color-' + val;
        cell.textContent = val;

        if (isInteractive) {
          cell.addEventListener('click', () => {
            currentGrid[r][c] = selectedColor;
            renderGrid(currentGrid, inputGridEl, true);
          });
        }
        containerEl.appendChild(cell);
      }
    }
  }

  // Load preset
  if (presetSelect) {
    presetSelect.addEventListener('change', (e) => {
      const presetKey = e.target.value;
      if (presets[presetKey]) {
        currentGrid = JSON.parse(JSON.stringify(presets[presetKey].grid));
        renderGrid(currentGrid, inputGridEl, true);
        if (outputGridEl) outputGridEl.innerHTML = '<div style="color:#64748b; font-size:0.85rem; padding:20px;">Tekan "Jalankan Solusi AI" untuk melihat hasil transformasi.</div>';
        if (ruleExplanationEl) ruleExplanationEl.textContent = 'Pilih atau modifikasi kisi di atas, lalu tekan tombol jalankan.';
        if (stepsListEl) stepsListEl.innerHTML = '';
        if (verifierBadge) verifierBadge.style.display = 'none';
      }
    });
  }

  async function executeSolve() {
    if (!solveBtn) return;
    solveBtn.disabled = true;
    solveBtn.innerHTML = '⚡ Menganalisis Pola Spasial...';

    const selectedPresetKey = presetSelect ? presetSelect.value : 'gravity';
    const op = presets[selectedPresetKey] ? presets[selectedPresetKey].op : 'auto';

    try {
      const res = await fetch('/api/ai/solve-grid/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ grid: currentGrid, operation: op })
      });

      const data = await res.json();
      solveBtn.disabled = false;
      solveBtn.innerHTML = '⚡ Jalankan Solusi AI (Neuro-Symbolic Solver)';

      if (data.status === 'success') {
        renderGrid(data.output_grid, outputGridEl, false);
        if (ruleExplanationEl) ruleExplanationEl.textContent = data.rule_explanation;
        if (verifierBadge) verifierBadge.style.display = 'inline-flex';
        
        if (stepsListEl) {
          stepsListEl.innerHTML = '';
          data.reasoning_steps.forEach((step, idx) => {
            const li = document.createElement('li');
            li.style.marginBottom = '6px';
            li.innerHTML = '<strong>Langkah ' + (idx + 1) + ':</strong> ' + step;
            stepsListEl.appendChild(li);
          });
        }
      }
    } catch (err) {
      solveBtn.disabled = false;
      solveBtn.innerHTML = '⚡ Jalankan Solusi AI';
      alert('Gagal mengeksekusi solver AI.');
    }
  }

  if (solveBtn) {
    solveBtn.addEventListener('click', executeSolve);
  }

  // Initial render
  if (inputGridEl) {
    renderGrid(currentGrid, inputGridEl, true);
  }
});