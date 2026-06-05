import math
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from generate_analysis import calculate_metrics  # noqa: E402


def test_fictional_periodontal_metrics() -> None:
    metrics = calculate_metrics(
        {
            "True Positive": 72,
            "False Positive": 18,
            "True Negative": 102,
            "False Negative": 8,
        }
    )

    expected = {
        "Sensitivity": 0.90,
        "Specificity": 0.85,
        "PPV": 0.80,
        "NPV": 102 / 110,
        "Accuracy": 0.87,
        "F1 score": 144 / 170,
    }
    for name, value in expected.items():
        assert math.isclose(metrics[name], value, rel_tol=1e-12)


if __name__ == "__main__":
    test_fictional_periodontal_metrics()
    print("All Python diagnostic accuracy tests passed.")
