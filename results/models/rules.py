FALLBACK = 'calendar_set'

def rule_based_predict(text):

    # Приводим текст к нижнему регистру
    t = text.lower()

    # 1. Установка будильника
    if ("будильник" in t or "разбуди" in t) and not any(
        w in t for w in ["выключи", "удали", "отмени",
                         "убери", "какие", "сколько"]
    ):
        return "alarm_set"

    # 2. Запрос погоды
    if "погод" in t or "прогноз" in t:
        return "weather_query"

    # 3. Шутки
    if "шутк" in t or "анекдот" in t or "пошути" in t:
        return "general_joke"

    # 4. Приготовление кофе
    if any(w in t for w in ["кофе", "капучино",
                            "эспрессо", "латте"]):
        return "iot_coffee"

    # 5. Кулинарные рецепты
    if "рецепт" in t or "приготов" in t:
        return "cooking_recipe"

    # 6. Воспроизведение музыки
    if "музык" in t or "песн" in t:
        return "play_music"

    # 7. Заказ такси
    if "такси" in t or "uber" in t or "убер" in t:
        return "transport_taxi"

    # 8. Создание событий календаря
    if any(w in t for w in [
        "напомни", "напоминани", "назначь",
        "добавь встреч", "уведомлени"
    ]):
        return "calendar_set"

    # Если правила не сработали — используем Majority
    return FALLBACK
