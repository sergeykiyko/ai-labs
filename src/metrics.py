"""Единый расчёт метрик классификации на весь семестр."""

from sklearn.metrics import accuracy_score, f1_score


def evaluate(y_true, y_pred) -> dict:
    """Считает accuracy и macro-F1 и возвращает словарь."""
    return {
        "accuracy": float(accuracy_score(y_true, y_pred)),
        "macro_f1": float(f1_score(y_true, y_pred, average="macro")),
    }
