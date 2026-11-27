# BankText

TF-IDF + logistic regression for document routing, with a manual-review threshold.

```bash
python -m venv .venv
# Activate the environment, then:
python -m pip install -r requirements.txt
python -m banktext
python -m unittest discover -s tests -v
```

`--data path.json` accepts the schema in `examples/input.json`.
`--output path.json` sets the report location (default: `results/report.json`).
Source: `banktext/core.py`; checks: `tests/`; inputs: `examples/`.

Uses supplied, disjoint train/test records. No OCR, unsupported-category detector, calibration guarantee, or financial authenticity checks. The small example checks execution only.

The checked-in report is an executed demonstration, not a real-world benchmark.
Seed: 42 where randomness is used. Python 3.12.
