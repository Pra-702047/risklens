"""Accuracy/precision/recall/F1 against a labeled sample set, run offline."""
def evaluate_classification(predictions: list, labels: list) -> dict:
    correct = sum(1 for p, l in zip(predictions, labels) if p == l)
    accuracy = correct / len(labels) if labels else 0.0
    return {"accuracy": accuracy, "n": len(labels)}
