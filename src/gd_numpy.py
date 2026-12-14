"""Градиентный спуск для y = b + w*x, loss = MSE."""

import numpy as np


def gradient_descent(x, y, lr, n_epochs, w0=0.0, b0=0.0):
    """Возвращает w, b, losses, w_history, b_history.

    Истории включают старт (w0, b0) до первого шага.
    losses содержит MSE после каждой эпохи.
    """
    # Приводим входы к массивам float и проверяем размерности
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    if x.ndim != 1 or y.ndim != 1 or len(x) == 0 or len(x) != len(y):
        raise ValueError("x и y должны быть непустыми одномерными массивами одной длины")
    if not (np.all(np.isfinite(x)) and np.all(np.isfinite(y))):
        raise ValueError("x и y должны содержать только конечные числа")

    # Проверяем шаг обучения lr и число эпох
    if isinstance(lr, bool) or not np.isfinite(lr) or lr <= 0:
        raise ValueError("lr должен быть конечным положительным числом")
    if isinstance(n_epochs, bool) or not isinstance(n_epochs, (int, np.integer)) or n_epochs < 0:
        raise ValueError("n_epochs должно быть неотрицательным целым числом")
    if not (np.isfinite(w0) and np.isfinite(b0)):
        raise ValueError("w0 и b0 должны быть конечными числами")

    # Стартовые параметры и история (индекс 0 — состояние до первого шага)
    w = float(w0)
    b = float(b0)
    w_history = [w]
    b_history = [b]
    losses = []
    n = len(x)

    # Основной цикл обучения: одна эпоха = полный проход по всем точкам
    for _ in range(n_epochs):
        with np.errstate(over="ignore", invalid="ignore"):
            # Предсказания, ошибки и градиенты при старых (w, b)
            y_pred = b + w * x
            error = y_pred - y
            dw = (2.0 / n) * np.sum(error * x)
            db = (2.0 / n) * np.sum(error)

            # Одновременное обновление обоих параметров
            w_new = w - lr * dw
            b_new = b - lr * db

            # Если параметры развалились (inf/nan), прерываем до сохранения
            if not (np.isfinite(w_new) and np.isfinite(b_new)):
                raise FloatingPointError("Уменьшите lr")

            # Считаем MSE после обновления
            y_pred_new = b_new + w_new * x
            loss = float(np.mean((y - y_pred_new) ** 2))

        if not np.isfinite(loss):
            raise FloatingPointError("Уменьшите lr")

        # Фиксируем шаг в параметрах и истории
        w = float(w_new)
        b = float(b_new)
        losses.append(loss)
        w_history.append(w)
        b_history.append(b)

    return w, b, losses, w_history, b_history
