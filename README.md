# PHI Span Detector DeBERTa v3

Lightweight GitHub project for the Hugging Face model [`bharathjanumpally/phi-span-detector-deberta-v3`](https://huggingface.co/bharathjanumpally/phi-span-detector-deberta-v3).

This repository keeps the code, docs, and helper scripts in GitHub while leaving the large model weights on Hugging Face. That makes the project easy to clone, review, and extend without using Git LFS.

## What this model does

This model detects Protected Health Information (PHI) spans in text using BIO token classification. It is designed for synthetic-data research workflows such as:

- clinical note de-identification prototypes
- redaction pipelines
- log-safety guardrails

The current PHI label set includes:

- `NAME`
- `DATE`
- `AGE`
- `PHONE`
- `EMAIL`
- `ADDRESS`
- `ID`
- `PROVIDER`
- `FACILITY`
- `LOCATION`

## Project layout

```text
.
├── examples/
│   └── predict.py
├── scripts/
│   └── download_model.py
├── src/
│   └── phi_span_detector/
│       ├── __init__.py
│       └── inference.py
├── .gitignore
├── pyproject.toml
└── README.md
```

## Quick start

### 1. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -e .
```

### 3. Run the example

```bash
python examples/predict.py
```

## Download the model locally

If you want the full model files on your machine without committing them to GitHub:

```bash
python scripts/download_model.py
```

By default this downloads the Hugging Face snapshot into `artifacts/phi-span-detector-deberta-v3/`.

## Use directly from Hugging Face

```python
from phi_span_detector import detect_phi_spans, redact_text

text = (
    "Patient John Smith (MRN: 001-23-4567) visited "
    "Boston Medical Center on 12/19/2025."
)

spans = detect_phi_spans(text)
safe_text = redact_text(text, spans)

print(spans)
print(safe_text)
```

## Notes

- This repository is intentionally lightweight and does not commit `model.safetensors`.
- For production use, pair detection with deterministic redaction and additional safety checks.
- The underlying model card notes that the training data is synthetic and should be evaluated carefully on real internal data before high-stakes use.

## Source

- Hugging Face model: [`bharathjanumpally/phi-span-detector-deberta-v3`](https://huggingface.co/bharathjanumpally/phi-span-detector-deberta-v3)

