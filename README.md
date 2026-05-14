# LLM Review Analyzer (GitHub Models API)

Пайплайн для автоматической классификации отзывов и извлечения из них данных с использованием LLM.
Проект создан для использования **API GitHub Models**.

## Описание задачи

Этот проект решает задачу **Классификации отзывов**. 
Скрипт выполняет следующий пайплайн:
1. Читает входные данные (список отзывов) из CSV-файла в папке `data`.
2. Формирует промпт для LLM и отправляет его через API (используется бесплатный эндпоинт `models.inference.ai.azure.com` от GitHub).
3. LLM определяет тональность отзыва (`positive`/`negative`/`neutral`) и выделяет главную тему.
4. Скрипт получает от LLM структурированный ответ и парсит JSON.
5. Результаты сохраняются в итоговый файл в папку `data`.

## Требования

- Python 3.14
- Установленные зависимости при помощи uv или poetry из файла `pyproject.toml`.
- Аккаунт GitHub (для получения токена)

## Как получить токен GitHub

Вместо API-ключа OpenAI используется [GitHub Personal Access Token](https://github.com/settings/tokens).
1. Перейдите в настройки GitHub -> Developer settings -> Personal access tokens -> Tokens (classic).
2. Нажмите **Generate new token (classic)**.
3. Укажите название и, при необходимости, минимальные права.
4. Скопируйте созданный токен.

*Убедитесь, что ваш аккаунт имеет доступ к GitHub Models (Copilot).*

## Инструкция по запуску

1. **Клонируйте репозиторий**:
   ```bash
   git clone https://github.com/4444urka/llm-review-analyzer
   cd llm-review-analyzer
   ```

2. **Установите зависимости**:
   ```bash
   uv sync
   # или
   poetry install
   ```

3. **Настройте переменные окружения**:
   Скопируйте файл `.env.example` в `.env`:
   ```bash
   cp .env.example .env
   ```
   Откройте файл `.env` и впишите туда ваш GitHub-токен:
   `GITHUB_TOKEN=ghp_ваш_токен`

4. **Запустите скрипт**:
   ```bash
   python src/process_reviews.py
   ```

## Пример работы

**Вход (`data/reviews.csv`):**
```csv
id,text
2,"Terrible customer support. I waited on hold for an hour and no one helped me resolve my refund."
```

**Выход (`data/results.json`):**
```json
{
    "id": "2",
    "text": "Terrible customer support. I waited on hold for an hour and no one helped me resolve my refund.",
    "analysis": {
        "sentiment": "negative",
        "topic": "поддержка"
    }
}
```