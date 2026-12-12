# Настройка окружения на macOS

Проект собран через **uv**, Python **3.12**. Файл `uv.lock` уже содержит зависимости для macOS (Intel и Apple Silicon). Папку `.venv` с Windows переносить не нужно: она в `.gitignore`, внутри Windows-бинарники (`Scripts\python.exe`), которые на Mac не запустятся.

Лучше клонировать репозиторий, а не копировать папку с диска. Если копируете каталог целиком, на Mac сначала удалите `.venv`.

## Установка

В Терминале:

```bash
# 1. uv, если его ещё нет
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Закройте и снова откройте Терминал, чтобы команда `uv` попала в `PATH`. Либо поставьте через Homebrew: `brew install uv`.

```bash
# 2. репозиторий
git clone <url-репозитория> ai-labs
cd ai-labs

# 3. Python 3.12 и зависимости из uv.lock (torch CPU, jupyter, scikit-learn и остальные)
uv sync
```

`uv` сам скачает Python 3.12, если его нет в системе. Отдельный Python из Homebrew не обязателен.

## Проверка и запуск ноутбуков

```bash
uv run python -c "import sklearn, torch, pandas; print('ok', torch.__version__)"
uv run jupyter lab
```

В Cursor откройте папку `ai-labs` и в ноутбуке выберите интерпретатор `.venv/bin/python` (на Windows это был `.venv\Scripts\python.exe`). Ядро Jupyter — то же окружение: пакет `ipykernel` уже в зависимостях.

Данные (`data/`) и ноутбуки (`notebooks/lab1.ipynb`, `notebooks/lab2.ipynb`) приезжают вместе с репозиторием.
