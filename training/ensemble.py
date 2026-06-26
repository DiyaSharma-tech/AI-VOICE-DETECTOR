from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ModelPrediction:
    label: str
    confidence: float


def majority_vote(predictions: list[ModelPrediction]) -> ModelPrediction:
    if not predictions:
        raise ValueError("at least one prediction is required")

    scores: dict[str, float] = {}
    counts: dict[str, int] = {}

    for prediction in predictions:
        scores[prediction.label] = scores.get(prediction.label, 0.0) + prediction.confidence
        counts[prediction.label] = counts.get(prediction.label, 0) + 1

    best_label = max(counts, key=lambda label: (counts[label], scores[label]))
    confidence = scores[best_label] / counts[best_label]
    return ModelPrediction(label=best_label, confidence=confidence)

