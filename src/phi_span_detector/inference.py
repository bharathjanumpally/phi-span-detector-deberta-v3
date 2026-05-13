from __future__ import annotations

from functools import lru_cache

from transformers import pipeline


DEFAULT_MODEL_ID = "bharathjanumpally/phi-span-detector-deberta-v3"


@lru_cache(maxsize=1)
def load_pipeline(model_id: str = DEFAULT_MODEL_ID):
    return pipeline(
        "token-classification",
        model=model_id,
        aggregation_strategy="simple",
    )


def detect_phi_spans(text: str, model_id: str = DEFAULT_MODEL_ID) -> list[dict]:
    ner = load_pipeline(model_id)
    predictions = ner(text)

    spans = []
    for item in predictions:
        spans.append(
            {
                "start": item["start"],
                "end": item["end"],
                "label": item["entity_group"],
                "score": round(float(item["score"]), 4),
                "text": item["word"],
            }
        )
    return spans


def redact_text(text: str, spans: list[dict]) -> str:
    redacted = text
    for span in sorted(spans, key=lambda item: item["start"], reverse=True):
        replacement = f"[{span['label']}]"
        redacted = redacted[: span["start"]] + replacement + redacted[span["end"] :]
    return redacted

