const presets = {
  balanced: { tp: 72, fp: 18, tn: 102, fn: 8 },
  screening: { tp: 77, fp: 36, tn: 84, fn: 3 },
  specific: { tp: 64, fp: 6, tn: 114, fn: 16 },
};

const metricDefinitions = [
  ["Sensitivity", "sensitivity", "Detects disease when disease is present"],
  ["Specificity", "specificity", "Rejects disease when disease is absent"],
  ["Positive predictive value", "ppv", "Probability of disease after a positive result"],
  ["Negative predictive value", "npv", "Probability of no disease after a negative result"],
  ["Accuracy", "accuracy", "Overall proportion classified correctly"],
  ["F1 score", "f1", "Balance between positive precision and sensitivity"],
  ["Sample prevalence", "prevalence", "Disease frequency in this study sample"],
];

const inputs = ["tp", "fp", "tn", "fn"].reduce((result, key) => {
  result[key] = document.getElementById(key);
  return result;
}, {});
const psrInputs = Array.from(document.querySelectorAll(".psr-select"));

function formatPercent(value) {
  return value === null ? "Not defined" : `${(value * 100).toFixed(1)}%`;
}

function renderMetricCards(metrics) {
  const grid = document.getElementById("metric-grid");
  grid.innerHTML = metricDefinitions.map(([label, key, description]) => {
    const value = metrics[key];
    const width = value === null ? 0 : Math.max(0, Math.min(100, value * 100));
    return `
      <article class="metric-card">
        <div><span>${label}</span><strong>${formatPercent(value)}</strong></div>
        <div class="metric-bar" aria-hidden="true"><i style="width: ${width}%"></i></div>
        <p>${description}</p>
      </article>
    `;
  }).join("");
}

function updateCalculator() {
  const values = Object.fromEntries(
    Object.entries(inputs).map(([key, input]) => [key, input.value === "" ? 0 : Number(input.value)])
  );

  try {
    const metrics = DiagnosticMetrics.calculateMetrics(values);
    document.getElementById("validation-message").textContent =
      metrics.total === 0 ? "Enter at least one observation to calculate diagnostic performance." : "";

    ["tp", "fp", "tn", "fn"].forEach((key) => {
      document.getElementById(`matrix-${key}`).textContent = metrics[key];
    });
    document.getElementById("sample-size").textContent = `n = ${metrics.total}`;

    renderMetricCards(metrics);
    document.getElementById("sensitivity-text").textContent = formatPercent(metrics.sensitivity);
    document.getElementById("specificity-text").textContent = formatPercent(metrics.specificity);
    document.getElementById("predictive-text").textContent =
      `${formatPercent(metrics.ppv)} / ${formatPercent(metrics.npv)}`;

    document.getElementById("research-note").textContent =
      metrics.total === 0
        ? "No interpretation is available until observations are entered."
        : `In this fictional sample of ${metrics.total} patients, the PSR threshold correctly classified ${metrics.tp + metrics.tn}. Predictive values should be interpreted alongside the ${(metrics.prevalence * 100).toFixed(1)}% sample prevalence and should not be assumed to transfer unchanged to another clinical population.`;
  } catch (error) {
    document.getElementById("validation-message").textContent = error.message;
  }
}

function loadPreset(name) {
  Object.entries(presets[name]).forEach(([key, value]) => {
    inputs[key].value = value;
  });
  document.querySelectorAll(".preset").forEach((button) => {
    button.classList.toggle("active", button.dataset.preset === name);
  });
  updateCalculator();
}

function updatePsrSummary() {
  const highestCode = Math.max(...psrInputs.map((input) => Number(input.value)));
  const positive = highestCode >= 3;
  document.getElementById("highest-psr").textContent = highestCode;
  const result = document.getElementById("psr-screen-result");
  result.textContent = positive ? "Screen positive" : "Screen negative";
  result.classList.toggle("negative", !positive);
}

Object.values(inputs).forEach((input) => input.addEventListener("input", updateCalculator));
psrInputs.forEach((input) => input.addEventListener("change", updatePsrSummary));
document.querySelectorAll(".preset").forEach((button) => {
  button.addEventListener("click", () => loadPreset(button.dataset.preset));
});
document.getElementById("reset-button").addEventListener("click", () => loadPreset("balanced"));

updateCalculator();
updatePsrSummary();
