// ── Character Counter ──
const inputText = document.getElementById('inputText');
const charCount = document.getElementById('charCount');

if (inputText) {
  inputText.addEventListener('input', () => {
    const len = inputText.value.length;
    charCount.textContent = `${len} / 2000 characters`;
    charCount.style.color = len > 1800 ? '#DC3545' : '#888';
  });
}

// ── Analyze Function ──
async function analyzeText() {
  const text = inputText.value.trim();
  const errorMsg = document.getElementById('errorMsg');
  const btnText = document.getElementById('btnText');
  const btnLoader = document.getElementById('btnLoader');
  const analyzeBtn = document.getElementById('analyzeBtn');

  // Reset error
  errorMsg.classList.add('d-none');

  // Validate
  if (!text) {
    showError('Please enter some text before analyzing.');
    return;
  }
  if (text.length < 10) {
    showError('Please enter at least 10 characters.');
    return;
  }

  // Show loader
  btnText.classList.add('d-none');
  btnLoader.classList.remove('d-none');
  analyzeBtn.disabled = true;

  try {
    const response = await fetch('/analyze', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ text })
    });

    const data = await response.json();

    if (!response.ok) {
      showError(data.error || 'Something went wrong. Please try again.');
      return;
    }

    // Show result modal
    showResultModal(data);

  } catch (err) {
    showError('Network error. Please check your connection and try again.');
  } finally {
    btnText.classList.remove('d-none');
    btnLoader.classList.add('d-none');
    analyzeBtn.disabled = false;
  }
}

// ── Show Error ──
function showError(msg) {
  const errorMsg = document.getElementById('errorMsg');
  errorMsg.textContent = msg;
  errorMsg.classList.remove('d-none');
}

// ── Build and Show Result Modal ──
function showResultModal(data) {
  const { emotion, confidence, scores, alert } = data;

  // Determine ring color class
  const ringClass = {
    'GREEN': 'ring-green',
    'YELLOW': 'ring-yellow',
    'AMBER': 'ring-amber',
    'RED': 'ring-red'
  }[alert.level] || 'ring-green';

  // Determine badge class
  const badgeClass = {
    'Normal': 'badge-normal',
    'Mild Anxiety': 'badge-mild',
    'Moderate Depression': 'badge-moderate',
    'Severe Distress': 'badge-severe'
  }[emotion] || 'badge-normal';

  // Build score bars
  const scoreColors = {
    'Normal': '#28A745',
    'Mild Anxiety': '#FFC107',
    'Moderate Depression': '#FD7E14',
    'Severe Distress': '#DC3545'
  };

  let scoreBarsHTML = '';
  for (const [label, score] of Object.entries(scores)) {
    scoreBarsHTML += `
      <div class="mb-2">
        <div class="d-flex justify-content-between score-bar-label">
          <span>${label}</span>
          <span>${score}%</span>
        </div>
        <div class="progress">
          <div class="progress-bar score-bar"
               style="width:${score}%; background:${scoreColors[label] || '#2E75B6'}">
          </div>
        </div>
      </div>`;
  }

  // Build helplines HTML
  let helplinesHTML = '';
  if (alert.helplines && alert.helplines.length > 0) {
    helplinesHTML = `
      <div class="helpline-card mt-3">
        <strong>📞 Helplines:</strong>
        ${alert.helplines.map(h => `
          <div class="d-flex justify-content-between align-items-center mt-2">
            <div>
              <div class="fw-bold small">${h.name}</div>
              <div class="text-muted" style="font-size:0.75rem">${h.hours}</div>
            </div>
            <a href="tel:${h.number}" class="helpline-number">${h.number}</a>
          </div>`).join('')}
      </div>`;
  }

  // Build full modal content
  const modalBody = document.getElementById('modalBody');
  modalBody.innerHTML = `
    <div class="text-center mb-4">
      <div class="confidence-ring ${ringClass}">${confidence}%</div>
      <div class="mt-2 text-muted small">Confidence Score</div>
      <div class="result-emotion-badge ${badgeClass} mt-2">
        ${alert.icon} ${emotion}
      </div>
    </div>

    <div class="mb-4">
      <h6 class="fw-bold">${alert.title}</h6>
      <p class="text-muted" style="font-size:0.9rem">${alert.message}</p>
      ${helplinesHTML}
    </div>

    <div class="mb-4">
      <h6 class="fw-bold">📊 Emotion Score Breakdown</h6>
      ${scoreBarsHTML}
    </div>

    <div class="advice-box">
      💡 <strong>Recommendation:</strong> ${alert.advice}
    </div>
  `;

  // Show modal
  const modal = new bootstrap.Modal(document.getElementById('resultModal'));
  modal.show();
}

// ── Allow Enter key to submit (Ctrl+Enter) ──
if (inputText) {
  inputText.addEventListener('keydown', (e) => {
    if (e.ctrlKey && e.key === 'Enter') {
      analyzeText();
    }
  });
}
