const assert = require("node:assert/strict");
const { calculateMetrics } = require("../metrics.js");

const result = calculateMetrics({ tp: 72, fp: 18, tn: 102, fn: 8 });

assert.equal(result.total, 200);
assert.equal(result.sensitivity, 0.9);
assert.equal(result.specificity, 0.85);
assert.equal(result.ppv, 0.8);
assert.ok(Math.abs(result.npv - 102 / 110) < 1e-12);
assert.equal(result.accuracy, 0.87);
assert.ok(Math.abs(result.f1 - 144 / 170) < 1e-12);
assert.equal(result.prevalence, 0.4);

const undefinedMetrics = calculateMetrics({ tp: 0, fp: 0, tn: 0, fn: 0 });
assert.equal(undefinedMetrics.sensitivity, null);
assert.equal(undefinedMetrics.accuracy, null);

assert.throws(
  () => calculateMetrics({ tp: -1, fp: 0, tn: 0, fn: 0 }),
  /non-negative/
);

console.log("All diagnostic metric tests passed.");
