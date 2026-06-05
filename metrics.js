(function (root, factory) {
  const api = factory();
  if (typeof module === "object" && module.exports) {
    module.exports = api;
  } else {
    root.DiagnosticMetrics = api;
  }
})(typeof globalThis !== "undefined" ? globalThis : this, function () {
  function safeDivide(numerator, denominator) {
    return denominator === 0 ? null : numerator / denominator;
  }

  function calculateMetrics(values) {
    const tp = Number(values.tp);
    const fp = Number(values.fp);
    const tn = Number(values.tn);
    const fn = Number(values.fn);
    const counts = [tp, fp, tn, fn];

    if (counts.some((value) => !Number.isFinite(value) || value < 0)) {
      throw new Error("Counts must be non-negative numbers.");
    }

    const total = tp + fp + tn + fn;
    return {
      tp,
      fp,
      tn,
      fn,
      total,
      sensitivity: safeDivide(tp, tp + fn),
      specificity: safeDivide(tn, tn + fp),
      ppv: safeDivide(tp, tp + fp),
      npv: safeDivide(tn, tn + fn),
      accuracy: safeDivide(tp + tn, total),
      prevalence: safeDivide(tp + fn, total),
      f1: safeDivide(2 * tp, 2 * tp + fp + fn),
    };
  }

  return { calculateMetrics };
});
