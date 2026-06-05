# Dental AI Diagnostic Accuracy Calculator

An interactive research portfolio project for evaluating the diagnostic performance of a fictional dental-radiology AI model.

The browser-based calculator accepts confusion-matrix counts and calculates:

- sensitivity
- specificity
- positive predictive value (PPV)
- negative predictive value (NPV)
- accuracy
- F1 score
- sample prevalence

The demonstration uses fictional aggregate data for an AI model screening bitewing radiographs for interproximal caries. It does not use patient data and must not be used for diagnosis.

## Interactive Calculator

Open `index.html` in a browser. No server or installation is required.

The calculator includes:

- live confusion-matrix inputs
- automatic metric calculation
- visual performance bars
- three fictional study presets
- plain-language interpretations
- responsive desktop and mobile layouts

## Fictional Study Example

The primary example represents 200 bitewing radiographs reviewed against a fictional reference standard:

| Result | Count |
|---|---:|
| True positive | 72 |
| False positive | 18 |
| True negative | 102 |
| False negative | 8 |

Calculated results:

- Sensitivity: 90.0%
- Specificity: 85.0%
- PPV: 80.0%
- NPV: 92.7%
- Accuracy: 87.0%
- F1 score: 84.7%

These values are educational examples, not results from a real clinical study.

## Results Figures

### Diagnostic Performance

![Fictional bitewing AI diagnostic performance](figures/diagnostic_performance_summary.png)

The model detects 90% of caries-positive radiographs in the fictional sample. Its 85% specificity indicates that false-positive flags remain relevant when considering clinical workflow and unnecessary review.

### Confusion Matrix

![Fictional bitewing AI confusion matrix](figures/fictional_confusion_matrix.png)

The confusion matrix makes the model's errors visible. False negatives are especially important in a screening setting because a missed proximal lesion could delay clinical review.

### Threshold Trade-Off

![Fictional AI threshold trade-off](figures/threshold_tradeoff.png)

Changing an AI classification threshold changes its clinical behavior. Lower thresholds generally increase sensitivity but may generate more false-positive flags. Threshold selection should reflect the intended clinical role and consequences of each error type.

## Reproduce the Analysis

Install dependencies:

```bash
pip install -r requirements.txt
```

Generate all figures and the written results:

```bash
python src/generate_analysis.py
```

Run the Python metric verification:

```bash
python tests/test_analysis.py
```

The JavaScript formula test can also be run on a computer with Node.js:

```bash
node tests/test_metrics.js
```

## Repository Structure

```text
dental-ai-diagnostic-accuracy/
  index.html
  styles.css
  metrics.js
  app.js
  data/
    fictional_bitewing_counts.csv
    fictional_threshold_performance.csv
  figures/
    diagnostic_performance_summary.png
    fictional_confusion_matrix.png
    threshold_tradeoff.png
  src/
    generate_analysis.py
  tests/
    test_analysis.py
    test_metrics.js
  RESULTS.md
```

## Research Interpretation

Diagnostic accuracy cannot be represented by one number alone:

- Sensitivity describes performance among people with the target condition.
- Specificity describes performance among people without the target condition.
- PPV and NPV depend on disease prevalence in the evaluated population.
- Accuracy can be misleading when class distributions are highly imbalanced.
- External validation is needed before performance can be generalized.
- A dentist must interpret AI output alongside radiographic quality, clinical findings, and patient history.

## Portfolio Skills Demonstrated

- dental-radiology research interpretation
- diagnostic accuracy statistics
- JavaScript interface development
- Python data analysis and visualization
- reproducible research documentation
- responsible communication of AI limitations

## Important Limitation

This repository is an educational portfolio demonstration using fictional aggregate data. It is not a medical device, clinical decision-support system, or substitute for professional diagnosis.
