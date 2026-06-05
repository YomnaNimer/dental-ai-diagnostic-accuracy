# Periodontal Screening Diagnostic Accuracy Calculator

An interactive dental research portfolio project demonstrating Periodontal Screening and Recording (PSR) alongside a general-purpose diagnostic accuracy calculator.

The fictional validation example compares a positive periodontal screen, defined as a highest sextant code of `PSR >= 3`, with a comprehensive periodontal examination used as the reference standard.

The project uses fictional aggregate data only. It is not a clinical protocol, diagnostic device, or substitute for a comprehensive periodontal assessment.

## What The Interactive Tool Does

Open `index.html` in a browser. No server is required.

The tool includes:

- six PSR sextant selectors
- automatic display of the highest PSR code
- a fictional positive/negative screen interpretation using `PSR >= 3`
- editable true-positive, false-positive, true-negative, and false-negative counts
- sensitivity, specificity, PPV, NPV, accuracy, F1 score, and prevalence
- three example screening presets
- a live confusion matrix and plain-language interpretations

Although the demonstration is periodontal, the confusion-matrix calculator can evaluate any binary screening test or classifier.

## PSR Demonstration

PSR records the highest screening code in each sextant:

| Code | Simplified description used in this demonstration |
|---|---|
| 0 | Healthy screening findings |
| 1 | Bleeding after probing |
| 2 | Calculus or defective restorative margins |
| 3 | Coloured probe band partly visible |
| 4 | Coloured probe band not visible |
| * | Additional finding recorded separately |

In this portfolio example, a highest code of 3 or 4 is treated as a positive screen requiring further periodontal assessment. This threshold is an explicit analytic choice for the fictional validation exercise; PSR does not itself provide a complete periodontal diagnosis or stage.

## Fictional Validation Example

The example represents 200 fictional patients:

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

## Results Figures

### Diagnostic Performance

![Fictional PSR periodontal screening performance](figures/diagnostic_performance_summary.png)

At the fictional `PSR >= 3` cutoff, the screen identifies 90% of patients classified as having periodontal disease by the reference examination and correctly screens negative 85% of those without disease.

### Confusion Matrix

![Fictional PSR screening confusion matrix](figures/fictional_confusion_matrix.png)

The confusion matrix makes screening errors visible. False negatives are particularly important because disease may be present even when the screening result is negative.

### PSR Cutoff Trade-Off

![Fictional PSR cutoff trade-off](figures/threshold_tradeoff.png)

The fictional cutoff analysis demonstrates a general screening principle: lower cutoffs increase sensitivity but reduce specificity, while higher cutoffs do the opposite. The intended use and consequences of missed disease versus unnecessary follow-up should guide a validation study.

## Reproduce The Analysis

Install dependencies:

```bash
pip install -r requirements.txt
```

Generate all figures and `RESULTS.md`:

```bash
python src/generate_analysis.py
```

Run the Python verification:

```bash
python tests/test_analysis.py
```

The JavaScript formula test can also be run where Node.js is installed:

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
    fictional_periodontal_counts.csv
    fictional_psr_cutoff_performance.csv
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

- Sensitivity describes performance among patients with the target condition.
- Specificity describes performance among patients without the target condition.
- PPV and NPV depend on disease prevalence in the evaluated population.
- Accuracy can be misleading when groups are imbalanced.
- Screening performance depends on the chosen positive threshold and reference standard.
- External validation is necessary before results can be generalized.
- PSR is a screening approach and does not replace comprehensive periodontal charting, diagnosis, staging, or grading.

## Skills Demonstrated

- periodontal screening interpretation
- diagnostic accuracy statistics
- JavaScript interface development
- Python analysis and visualization
- reproducible research documentation
- responsible communication of screening limitations
