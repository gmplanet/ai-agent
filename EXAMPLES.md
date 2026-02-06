# 📚 Примеры настройки моделей

## Базовая настройка

### 1. Смена модели по умолчанию

В `config.py`:
```python
DEFAULT_MODEL = "gpt-4-turbo"  # Было: "claude-sonnet-4"
```

Или в `.env`:
```env
DEFAULT_MODEL=gpt-4-turbo
```

### 2. Прямое указание ID модели

В `.env`:
```env
MODEL_ID=anthropic/claude-opus-4
```

## Продвинутая настройка

### 3. Добавление своей модели

В `config.py` добавьте в `AVAILABLE_MODELS`:

```python
AVAILABLE_MODELS = {
    # ... существующие модели ...
    
    "my-custom-model": {
        "id": "provider/model-name",
        "name": "Моя Кастомная Модель",
        "description": "Специальная модель для моих задач",
        "context": "200k tokens"
    },
}
```

Теперь можете использовать:
```bash
python ai_agent.py
Вы: /switch my-custom-model
```

### 4. Настройка параметров генерации

В `config.py`:
```python
GENERATION_PARAMS = {
    "temperature": 0.9,    # Больше креативности
    "max_tokens": 8000,    # Больше длина ответа
    "top_p": 0.95,
}
```

Или в `.env`:
```env
TEMPERATURE=0.9
MAX_TOKENS=8000
```

### 5. Разные системные промпты

В `config.py`:
```python
SYSTEM_PROMPTS = {
    "default": "Ты полезный AI ассистент...",
    
    "coder": """Ты опытный программист. Пиши чистый, 
    эффективный код с комментариями. Следуй best practices.""",
    
    "teacher": """Ты терпеливый учитель. Объясняй сложные 
    вещи простыми словами, используй примеры и аналогии.""",
    
    "analyzer": """Ты аналитик данных. Давай детальный 
    анализ, подкрепленный фактами и цифрами.""",
}

DEFAULT_SYSTEM_PROMPT = "coder"  # Выбираем промпт
```

## Примеры использования

### Пример 1: Быстрая модель для простых задач

`config.py`:
```python
DEFAULT_MODEL = "claude-haiku-4"  # Самая быстрая

GENERATION_PARAMS = {
    "temperature": 0.3,    # Низкая для точности
    "max_tokens": 1000,    # Короткие ответы
}
```

### Пример 2: Мощная модель для сложных задач

`config.py`:
```python
DEFAULT_MODEL = "claude-opus-4"  # Самая мощная

GENERATION_PARAMS = {
    "temperature": 0.7,
    "max_tokens": 8000,    # Длинные ответы
}

DEFAULT_SYSTEM_PROMPT = "analyzer"
```

### Пример 3: Креативная модель

`config.py`:
```python
DEFAULT_MODEL = "gpt-4o"

GENERATION_PARAMS = {
    "temperature": 0.9,    # Высокая креативность
    "max_tokens": 4000,
}

DEFAULT_SYSTEM_PROMPT = "creative"
```

### Пример 4: Экономная конфигурация

`config.py`:
```python
DEFAULT_MODEL = "gpt-3.5-turbo"  # Дешевая модель

GENERATION_PARAMS = {
    "temperature": 0.5,
    "max_tokens": 2000,
}

TAVILY_SEARCH_PARAMS = {
    "search_depth": "basic",    # Быстрый поиск
    "max_results": 3,           # Меньше результатов
}
```

## Смена модели в процессе работы

### В CLI:
```bash
python ai_agent.py

Вы: /models
# Показывает все доступные модели

Вы: /switch gpt-4-turbo
✓ Модель изменена на: GPT-4 Turbo

Вы: /model
# Показывает текущую модель
```

### В коде:
```python
from ai_agent import AIAgent

agent = AIAgent()

# Смена по ключу
agent.set_model("gpt-4-turbo")

# Смена по полному ID
agent.set_model("anthropic/claude-opus-4")

# Получить текущую модель
info = agent.get_current_model()
print(f"Используется: {info['name']}")
```

## Сравнение моделей

### По скорости:
1. 🚀 `claude-haiku-4` - самая быстрая
2. ⚡ `gpt-3.5-turbo` - быстрая
3. 🏃 `claude-sonnet-4` - средняя
4. 🐢 `claude-opus-4` - медленная, но мощная

### По стоимости (приблизительно):
1. 💰 `gpt-3.5-turbo` - ~$0.001/1K tokens
2. 💰💰 `claude-haiku-4` - ~$0.25/1M tokens
3. 💰💰💰 `claude-sonnet-4` - ~$3/1M tokens
4. 💰💰💰💰 `claude-opus-4` - ~$15/1M tokens

### По качеству:
1. ⭐⭐⭐⭐⭐ `claude-opus-4` - лучшее
2. ⭐⭐⭐⭐ `gpt-4-turbo` - отличное
3. ⭐⭐⭐⭐ `claude-sonnet-4` - отличное
4. ⭐⭐⭐ `claude-haiku-4` - хорошее

### По размеру контекста:
1. 🎯 `gemini-pro-1.5` - 1M tokens
2. 📄 `claude-sonnet-4` - 200k tokens
3. 📄 `gpt-4-turbo` - 128k tokens
4. 📃 `gpt-3.5-turbo` - 16k tokens

## Рекомендации

### Для программирования:
```python
DEFAULT_MODEL = "claude-sonnet-4"
DEFAULT_SYSTEM_PROMPT = "coder"
TEMPERATURE = 0.3  # Точность важнее креативности
```

### Для творчества:
```python
DEFAULT_MODEL = "gpt-4o"
DEFAULT_SYSTEM_PROMPT = "creative"
TEMPERATURE = 0.9  # Максимум креативности
```

### Для анализа данных:
```python
DEFAULT_MODEL = "claude-opus-4"
DEFAULT_SYSTEM_PROMPT = "analyzer"
TEMPERATURE = 0.5
```

### Для быстрых ответов:
```python
DEFAULT_MODEL = "claude-haiku-4"
TEMPERATURE = 0.3
MAX_TOKENS = 1000
```

## Советы

1. **Начните с `claude-sonnet-4`** - лучший баланс цены и качества
2. **Используйте `.env` для ключей** - безопаснее чем хардкод
3. **Настраивайте `config.py` под задачи** - разные модели для разных целей
4. **Следите за балансом OpenRouter** - некоторые модели дорогие
5. **Экспериментируйте с temperature** - 0.3 для точности, 0.9 для креативности

## Где посмотреть актуальные модели

- OpenRouter: https://openrouter.ai/models
- Anthropic: https://docs.anthropic.com/models
- OpenAI: https://platform.openai.com/docs/models
