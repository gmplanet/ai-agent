# 🚀 Быстрый старт

## 1. Установка

```bash
pip install flask requests python-dotenv
```

## 2. Настройка API ключей

Создайте файл `.env`:

```bash
cp .env.example .env
```

Отредактируйте `.env` и добавьте ваши ключи:
```env
OPENROUTER_API_KEY=sk-or-ваш_ключ
TAVILY_API_KEY=tvly-ваш_ключ
```

## 3. Выбор модели (опционально)

Откройте `config.py` и измените:

```python
DEFAULT_MODEL = "claude-sonnet-4"  # Выберите модель
```

**Доступные модели:**
- `claude-sonnet-4` - рекомендуется
- `claude-opus-4` - самая мощная
- `gpt-4-turbo` - OpenAI
- `llama-3.1-70b` - открытая модель
- И многие другие в `config.py`

## 4. Запуск

**Консоль:**
```bash
python ai_agent.py
```

**Браузер:**
```bash
python web_app.py
# Откройте http://localhost:5000
```

**Или используйте лаунчер:**
```bash
./start.sh  # Linux/Mac
start.bat   # Windows
```

## 5. Использование

### CLI команды:
- `/models` - показать все модели
- `/switch gpt-4-turbo` - сменить модель
- `/search вопрос` - поиск в интернете
- `/clear` - очистить историю

### Веб-интерфейс:
- Кнопка "🤖 Сменить модель" - выбор модели
- Чекбокс "🔍 Искать в интернете" - поиск
- Кнопка "⚙️ Настройки API" - изменить ключи

## Настройка моделей

В `config.py` вы можете:
- Добавлять новые модели
- Менять модель по умолчанию
- Настраивать температуру и параметры
- Изменять системные промпты

**Пример добавления модели:**
```python
AVAILABLE_MODELS = {
    "my-model": {
        "id": "provider/model-id",
        "name": "Название",
        "description": "Описание",
        "context": "128k tokens"
    }
}
```

## Где получить API ключи

- **OpenRouter**: https://openrouter.ai/keys
- **Tavily**: https://tavily.com/

## Помощь

Полная документация в `README.md`
