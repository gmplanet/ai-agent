"""
Конфигурация AI агента
Здесь вы можете настроить модели и параметры
"""

# ========================================
# НАСТРОЙКИ МОДЕЛЕЙ
# ========================================

# Доступные модели OpenRouter
# Полный список: https://openrouter.ai/models


AVAILABLE_MODELS = {
    # --- Sourceful ---
    "riverflow-v2-pro": {
        "id": "sourceful/riverflow-v2-pro",
        "name": "Sourceful: Riverflow V2 Pro",
        "description": "Флагманская модель Riverflow V2 Pro",
        "context": "8k tokens"
    },
    "riverflow-v2-fast": {
        "id": "sourceful/riverflow-v2-fast",
        "name": "Sourceful: Riverflow V2 Fast",
        "description": "Оптимизированная по скорости версия Riverflow V2",
        "context": "8k tokens"
    },
    "riverflow-v2-max-preview": {
        "id": "sourceful/riverflow-v2-max-preview",
        "name": "Sourceful: Riverflow V2 Max Preview",
        "description": "Preview-версия с максимальной производительностью",
        "context": "8k tokens"
    },
    "riverflow-v2-standard-preview": {
        "id": "sourceful/riverflow-v2-standard-preview",
        "name": "Sourceful: Riverflow V2 Standard Preview",
        "description": "Стандартная preview-версия Riverflow V2",
        "context": "8k tokens"
    },
    "riverflow-v2-fast-preview": {
        "id": "sourceful/riverflow-v2-fast-preview",
        "name": "Sourceful: Riverflow V2 Fast Preview",
        "description": "Быстрая preview-версия Riverflow V2",
        "context": "8k tokens"
    },

    # --- StepFun & Arcee & Upstage ---
    "step-3-5-flash": {
        "id": "stepfun/step-3.5-flash",
        "name": "StepFun: Step 3.5 Flash (free)",
        "description": "Высокоскоростная модель с контекстом 256k",
        "context": "256k tokens"
    },
    "trinity-large-preview": {
        "id": "arcee/trinity-large-preview",
        "name": "Arcee AI: Trinity Large Preview (free)",
        "description": "Большая предварительная модель Trinity",
        "context": "131k tokens"
    },
    "trinity-mini": {
        "id": "arcee/trinity-mini",
        "name": "Arcee AI: Trinity Mini (free)",
        "description": "Компактная версия Trinity",
        "context": "131k tokens"
    },
    "solar-pro-3": {
        "id": "upstage/solar-pro-3",
        "name": "Upstage: Solar Pro 3 (free)",
        "description": "Продвинутая модель Solar Pro",
        "context": "128k tokens"
    },

    # --- LiquidAI ---
    "lfm-2-5-1-2b-thinking": {
        "id": "liquidai/lfm-2.5-1.2b-thinking",
        "name": "LiquidAI: LFM2.5-1.2B-Thinking (free)",
        "description": "Модель LiquidAI для аналитических задач",
        "context": "32k tokens"
    },
    "lfm-2-5-1-2b-instruct": {
        "id": "liquidai/lfm-2.5-1.2b-instruct",
        "name": "LiquidAI: LFM2.5-1.2B-Instruct (free)",
        "description": "Инструктивная модель LiquidAI",
        "context": "32k tokens"
    },

    # --- Black Forest Labs (FLUX) ---
    "flux-2-klein-4b": {
        "id": "black-forest/flux-2-klein-4b",
        "name": "Black Forest Labs: FLUX.2 Klein 4B",
        "description": "Легкая модель семейства FLUX.2",
        "context": "40k tokens"
    },
    "flux-2-max": {
        "id": "black-forest/flux-2-max",
        "name": "Black Forest Labs: FLUX.2 Max",
        "description": "Максимальная версия FLUX.2",
        "context": "46k tokens"
    },
    "flux-2-flex": {
        "id": "black-forest/flux-2-flex",
        "name": "Black Forest Labs: FLUX.2 Flex",
        "description": "Гибкая версия FLUX.2",
        "context": "67k tokens"
    },
    "flux-2-pro": {
        "id": "black-forest/flux-2-pro",
        "name": "Black Forest Labs: FLUX.2 Pro",
        "description": "Профессиональная версия FLUX.2",
        "context": "46k tokens"
    },

    # --- NVIDIA ---
    "nemotron-3-nano-30b": {
        "id": "nvidia/nemotron-3-nano-30b-a3b",
        "name": "NVIDIA: Nemotron 3 Nano 30B A3B (free)",
        "description": "Эффективная Nano-модель от NVIDIA",
        "context": "256k tokens"
    },
    "nemotron-nano-12b-2-vl": {
        "id": "nvidia/nemotron-nano-12b-2-vl",
        "name": "NVIDIA: Nemotron Nano 12B 2 VL (free)",
        "description": "Мультимодальная Nano-версия",
        "context": "128k tokens"
    },
    "nemotron-nano-9b-v2": {
        "id": "nvidia/nemotron-nano-9b-v2",
        "name": "NVIDIA: Nemotron Nano 9B V2 (free)",
        "description": "Компактная модель второго поколения",
        "context": "128k tokens"
    },

    # --- ByteDance & Z.AI ---
    "seedream-4-5": {
        "id": "bytedance/seedream-4.5",
        "name": "ByteDance Seed: Seedream 4.5",
        "description": "Мультимедийная модель от ByteDance",
        "context": "4k tokens"
    },
    "glm-4-5-air": {
        "id": "z-ai/glm-4.5-air",
        "name": "Z.AI: GLM 4.5 Air (free)",
        "description": "Легкая и быстрая версия GLM 4.5",
        "context": "131k tokens"
    },

    # --- TNG (Chimera) ---
    "r1t-chimera": {
        "id": "tng/r1t-chimera",
        "name": "TNG: R1T Chimera (free)",
        "description": "Специализированная модель Chimera",
        "context": "163k tokens"
    },
    "deepseek-r1t2-chimera": {
        "id": "tng/deepseek-r1t2-chimera",
        "name": "TNG: DeepSeek R1T2 Chimera (free)",
        "description": "Гибрид на базе DeepSeek R1",
        "context": "163k tokens"
    },
    "deepseek-r1t-chimera": {
        "id": "tng/deepseek-r1t-chimera",
        "name": "TNG: DeepSeek R1T Chimera (free)",
        "description": "Версия Chimera с интеграцией DeepSeek",
        "context": "163k tokens"
    },

    # --- Qwen ---
    "qwen3-next-80b-a3b": {
        "id": "qwen/qwen3-next-80b-a3b-instruct",
        "name": "Qwen: Qwen3 Next 80B A3B Instruct (free)",
        "description": "Мощная инструктивная модель Qwen3",
        "context": "262k tokens"
    },
    "qwen3-coder-480b-a35b": {
        "id": "qwen/qwen3-coder-480b-a35b",
        "name": "Qwen: Qwen3 Coder 480B A35B (free)",
        "description": "Специализированная модель для кодинга",
        "context": "262k tokens"
    },
    "qwen3-4b": {
        "id": "qwen/qwen3-4b",
        "name": "Qwen: Qwen3 4B (free)",
        "description": "Малая модель Qwen3",
        "context": "40k tokens"
    },

    # --- OpenAI (OSS) & Venice ---
    "gpt-oss-120b": {
        "id": "openai/gpt-oss-120b",
        "name": "OpenAI: gpt-oss-120b (free)",
        "description": "Открытая архитектура от OpenAI (120B)",
        "context": "131k tokens"
    },
    "gpt-oss-20b": {
        "id": "openai/gpt-oss-20b",
        "name": "OpenAI: gpt-oss-20b (free)",
        "description": "Компактная открытая модель OpenAI",
        "context": "131k tokens"
    },
    "venice-uncensored": {
        "id": "venice/venice-uncensored",
        "name": "Venice: Uncensored (free)",
        "description": "Модель без цензурных ограничений",
        "context": "32k tokens"
    },

    # --- Google Gemma ---
    "gemma-3n-2b": {
        "id": "google/gemma-3n-2b",
        "name": "Google: Gemma 3n 2B (free)",
        "description": "Микро-модель Gemma 3n",
        "context": "8k tokens"
    },
    "gemma-3n-4b": {
        "id": "google/gemma-3n-4b",
        "name": "Google: Gemma 3n 4B (free)",
        "description": "Оптимизированная Gemma 3n 4B",
        "context": "8k tokens"
    },
    "gemma-3-4b": {
        "id": "google/gemma-3-4b",
        "name": "Google: Gemma 3 4B (free)",
        "description": "Базовая Gemma 3 4B",
        "context": "32k tokens"
    },
    "gemma-3-12b": {
        "id": "google/gemma-3-12b",
        "name": "Google: Gemma 3 12B (free)",
        "description": "Средняя модель Gemma 3",
        "context": "32k tokens"
    },
    "gemma-3-27b": {
        "id": "google/gemma-3-27b",
        "name": "Google: Gemma 3 27B (free)",
        "description": "Старшая модель Gemma 3",
        "context": "131k tokens"
    },

    # --- DeepSeek, Mistral, Meta, Nous ---
    "deepseek-r1-0528": {
        "id": "deepseek/deepseek-r1-0528",
        "name": "DeepSeek: R1 0528 (free)",
        "description": "Актуальная версия DeepSeek R1",
        "context": "163k tokens"
    },
    "mistral-small-3-1-24b": {
        "id": "mistral/mistral-small-3.1-24b",
        "name": "Mistral: Mistral Small 3.1 24B (free)",
        "description": "Эффективная модель от Mistral AI",
        "context": "128k tokens"
    },
    "llama-3-3-70b": {
        "id": "meta/llama-3.3-70b-instruct",
        "name": "Meta: Llama 3.3 70B Instruct (free)",
        "description": "Последнее поколение Llama 70B",
        "context": "128k tokens"
    },
    "llama-3-2-3b": {
        "id": "meta/llama-3.2-3b-instruct",
        "name": "Meta: Llama 3.2 3B Instruct (free)",
        "description": "Легкая инструктивная Llama",
        "context": "131k tokens"
    },
    "hermes-3-405b": {
        "id": "nous/hermes-3-405b-instruct",
        "name": "Nous: Hermes 3 405B Instruct (free)",
        "description": "Гигантская модель на базе Llama 3",
        "context": "131k tokens"
    },

    # --- Embedding Models ---
    "gte-base": {
        "id": "thenlper/gte-base",
        "name": "Thenlper: GTE-Base",
        "description": "Базовая модель для эмбеддингов",
        "context": "512 tokens"
    },
    "e5-base-v2": {
        "id": "intfloat/e5-base-v2",
        "name": "Intfloat: E5-Base-v2",
        "description": "Популярная модель E5",
        "context": "512 tokens"
    },
    "bge-m3": {
        "id": "baai/bge-m3",
        "name": "BAAI: bge-m3",
        "description": "Мультиязычная модель с большим контекстом",
        "context": "8k tokens"
    }
    # (Остальные эмбеддинги добавляются по аналогии)
}

# ========================================
# МОДЕЛЬ ПО УМОЛЧАНИЮ
# ========================================
# Выберите ключ из AVAILABLE_MODELS выше
# Например: "claude-sonnet-4", "gpt-4-turbo", "llama-3.1-70b"

DEFAULT_MODEL = "arcee-ai/trinity-large-preview:free"

# ========================================
# ПАРАМЕТРЫ ГЕНЕРАЦИИ
# ========================================

GENERATION_PARAMS = {
    "temperature": 0.2,        # Креативность (0.0 - 1.0)
    "max_tokens": 4000,        # Максимум токенов в ответе
    "top_p": 1.0,              # Nucleus sampling
}

# ========================================
# НАСТРОЙКИ ПОИСКА TAVILY
# ========================================

TAVILY_SEARCH_PARAMS = {
    "search_depth": "advanced",  # "basic" или "advanced"
    "max_results": 5,            # Количество результатов (1-10)
    "include_answer": True,      # Включить прямой ответ
    "include_raw_content": False # Включить сырой контент
}

# ========================================
# НАСТРОЙКИ ВЕБ-СЕРВЕРА
# ========================================

WEB_SERVER = {
    "host": "0.0.0.0",  # 0.0.0.0 для доступа из сети, localhost только локально
    "port": 5000,        # Порт сервера
    "debug": True        # Режим отладки
}

# ========================================
# СИСТЕМНЫЕ ПРОМПТЫ (опционально)
# ========================================

SYSTEM_PROMPTS = {
    "default": """Ты полезный AI ассистент. Отвечай четко, информативно и дружелюбно. 
Используй найденную информацию из интернета, когда она доступна.""",
    
    "creative": """Ты креативный AI помощник. Будь изобретательным, используй метафоры 
и примеры. Делай ответы интересными и запоминающимися.""",
    
    "professional": """Ты профессиональный AI консультант. Давай точные, структурированные 
ответы. Используй деловой стиль общения.""",
    
    "concise": """Ты лаконичный AI помощник. Давай краткие и точные ответы без 
лишних деталей."""
}

# Выберите системный промпт по умолчанию
DEFAULT_SYSTEM_PROMPT = "default"

# ========================================
# ФУНКЦИИ ПОМОЩНИКИ
# ========================================

def get_model_id(model_key: str = None) -> str:
    """Получить ID модели по ключу"""
    if model_key is None:
        model_key = DEFAULT_MODEL
    
    if model_key in AVAILABLE_MODELS:
        return AVAILABLE_MODELS[model_key]["id"]
    
    # Если передан полный ID, вернуть как есть
    return model_key


def get_model_info(model_key: str = None) -> dict:
    """Получить информацию о модели"""
    if model_key is None:
        model_key = DEFAULT_MODEL
    
    return AVAILABLE_MODELS.get(model_key, {
        "id": model_key,
        "name": "Custom Model",
        "description": "Пользовательская модель",
        "context": "Unknown"
    })


def list_models() -> dict:
    """Получить список всех доступных моделей"""
    return AVAILABLE_MODELS


def get_system_prompt(prompt_key: str = None) -> str:
    """Получить системный промпт"""
    if prompt_key is None:
        prompt_key = DEFAULT_SYSTEM_PROMPT
    
    return SYSTEM_PROMPTS.get(prompt_key, SYSTEM_PROMPTS["default"])
