"""
AI Agent with OpenRouter and Tavily integration
Supports both CLI and web interface
"""

import os
import json
import requests
from typing import List, Dict, Optional
from datetime import datetime
from dotenv import load_dotenv
import config

# Загрузка переменных из .env файла
load_dotenv()


class AIAgent:
    def __init__(self, openrouter_api_key: str = None, tavily_api_key: str = None, model: str = None):
        # Загружаем ключи из .env если не переданы напрямую
        self.openrouter_api_key = openrouter_api_key or os.getenv("OPENROUTER_API_KEY")
        self.tavily_api_key = tavily_api_key or os.getenv("TAVILY_API_KEY")
        
        # Определяем модель
        if model:
            self.model = model
        elif os.getenv("MODEL_ID"):
            self.model = os.getenv("MODEL_ID")
        elif os.getenv("DEFAULT_MODEL"):
            self.model = config.get_model_id(os.getenv("DEFAULT_MODEL"))
        else:
            self.model = config.get_model_id(config.DEFAULT_MODEL)
        
        self.conversation_history: List[Dict] = []
        self.current_model_info = None
        self._update_model_info()
        
        # Параметры генерации из конфига или .env
        self.temperature = float(os.getenv("TEMPERATURE", config.GENERATION_PARAMS["temperature"]))
        self.max_tokens = int(os.getenv("MAX_TOKENS", config.GENERATION_PARAMS["max_tokens"]))
        
    def _update_model_info(self):
        """Обновить информацию о текущей модели"""
        # Попробуем найти модель в конфиге
        for key, model_data in config.AVAILABLE_MODELS.items():
            if model_data["id"] == self.model:
                self.current_model_info = model_data
                return
        
        # Если не найдено, создаем базовую информацию
        self.current_model_info = {
            "id": self.model,
            "name": self.model.split("/")[-1] if "/" in self.model else self.model,
            "description": "Custom model",
            "context": "Unknown"
        }
    
    def set_model(self, model_key_or_id: str):
        """
        Сменить модель
        
        Args:
            model_key_or_id: Ключ из config.py (например "claude-sonnet-4") 
                           или полный ID модели (например "anthropic/claude-sonnet-4")
        """
        # Проверяем, это ключ или ID
        if model_key_or_id in config.AVAILABLE_MODELS:
            self.model = config.get_model_id(model_key_or_id)
            print(f"✓ Модель изменена на: {config.AVAILABLE_MODELS[model_key_or_id]['name']}")
        else:
            self.model = model_key_or_id
            print(f"✓ Модель изменена на: {model_key_or_id}")
        
        self._update_model_info()
    
    def get_current_model(self) -> dict:
        """Получить информацию о текущей модели"""
        return self.current_model_info
    
    def list_available_models(self):
        """Показать список доступных моделей"""
        print("\n" + "="*60)
        print("ДОСТУПНЫЕ МОДЕЛИ")
        print("="*60 + "\n")
        
        for key, model in config.AVAILABLE_MODELS.items():
            current = " ⭐ ТЕКУЩАЯ" if model["id"] == self.model else ""
            print(f"[{key}]{current}")
            print(f"  Название: {model['name']}")
            print(f"  ID: {model['id']}")
            print(f"  Описание: {model['description']}")
            print(f"  Контекст: {model['context']}")
            print()
        
    def search_web(self, query: str) -> str:
        """Поиск информации через Tavily API"""
        try:
            url = "https://api.tavily.com/search"
            payload = {
                "api_key": self.tavily_api_key,
                "query": query,
                **config.TAVILY_SEARCH_PARAMS
            }
            
            response = requests.post(url, json=payload, timeout=30)
            response.raise_for_status()
            data = response.json()
            
            # Формируем результат
            result = f"Ответ: {data.get('answer', 'Нет ответа')}\n\nИсточники:\n"
            for i, item in enumerate(data.get('results', []), 1):
                result += f"{i}. {item.get('title', 'Без названия')}\n"
                result += f"   URL: {item.get('url', 'N/A')}\n"
                result += f"   {item.get('content', '')[:200]}...\n\n"
            
            return result
        except Exception as e:
            return f"Ошибка поиска: {str(e)}"
    
    def chat(self, user_message: str, use_search: bool = False, system_prompt: str = None) -> str:
        """Основной метод для общения с AI"""
        
        # Если нужен поиск, сначала ищем информацию
        search_context = ""
        if use_search:
            print("🔍 Выполняю поиск в интернете...")
            search_context = self.search_web(user_message)
            user_message = f"Вопрос пользователя: {user_message}\n\nНайденная информация:\n{search_context}\n\nОтветь на вопрос пользователя, используя найденную информацию."
        
        # Добавляем сообщение в историю
        self.conversation_history.append({
            "role": "user",
            "content": user_message
        })
        
        try:
            # Запрос к OpenRouter
            url = "https://openrouter.ai/api/v1/chat/completions"
            headers = {
                "Authorization": f"Bearer {self.openrouter_api_key}",
                "Content-Type": "application/json"
            }
            
            # Формируем сообщения с системным промптом если нужно
            messages = self.conversation_history.copy()
            if system_prompt or config.DEFAULT_SYSTEM_PROMPT:
                prompt = system_prompt or config.get_system_prompt()
                messages.insert(0, {
                    "role": "system",
                    "content": prompt
                })
            
            payload = {
                "model": self.model,
                "messages": messages,
                "temperature": self.temperature,
                "max_tokens": self.max_tokens
            }
            
            response = requests.post(url, headers=headers, json=payload, timeout=60)
            response.raise_for_status()
            data = response.json()
            
            # Извлекаем ответ
            assistant_message = data['choices'][0]['message']['content']
            
            # Добавляем ответ в историю
            self.conversation_history.append({
                "role": "assistant",
                "content": assistant_message
            })
            
            return assistant_message
            
        except Exception as e:
            error_msg = f"Ошибка API: {str(e)}"
            print(error_msg)
            return error_msg
    
    def clear_history(self):
        """Очистка истории диалога"""
        self.conversation_history = []
        print("✓ История диалога очищена")
    
    def save_history(self, filename: str = "conversation_history.json"):
        """Сохранение истории в файл"""
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump({
                    "timestamp": datetime.now().isoformat(),
                    "model": self.model,
                    "model_info": self.current_model_info,
                    "history": self.conversation_history
                }, f, ensure_ascii=False, indent=2)
            print(f"✓ История сохранена в {filename}")
        except Exception as e:
            print(f"Ошибка сохранения: {e}")
    
    def load_history(self, filename: str = "conversation_history.json"):
        """Загрузка истории из файла"""
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.conversation_history = data.get("history", [])
                saved_model = data.get("model")
                if saved_model:
                    print(f"ℹ️  История использовала модель: {saved_model}")
            print(f"✓ История загружена из {filename}")
        except Exception as e:
            print(f"Ошибка загрузки: {e}")


def run_cli():
    """Запуск в режиме командной строки"""
    print("=" * 60)
    print("AI АГЕНТ - КОНСОЛЬНЫЙ РЕЖИМ")
    print("=" * 60)
    
    # Проверяем наличие .env файла
    if not os.path.exists(".env"):
        print("\n⚠️  ВНИМАНИЕ: Файл .env не найден!")
        print("Создайте файл .env на основе .env.example\n")
    
    # Получаем API ключи
    openrouter_key = os.getenv("OPENROUTER_API_KEY")
    tavily_key = os.getenv("TAVILY_API_KEY")
    
    if not openrouter_key:
        openrouter_key = input("Введите OpenRouter API ключ: ").strip()
    if not tavily_key:
        tavily_key = input("Введите Tavily API ключ: ").strip()
    
    agent = AIAgent(openrouter_key, tavily_key)
    
    print(f"\n✓ Используется модель: {agent.current_model_info['name']}")
    print(f"  ID: {agent.model}")
    print(f"  Контекст: {agent.current_model_info['context']}")
    
    print("\nДоступные команды:")
    print("  /search [вопрос] - Поиск в интернете")
    print("  /model - Показать текущую модель")
    print("  /models - Показать все доступные модели")
    print("  /switch [ключ] - Сменить модель (например: /switch gpt-4-turbo)")
    print("  /clear - Очистить историю")
    print("  /save - Сохранить историю")
    print("  /load - Загрузить историю")
    print("  /exit - Выход")
    print("\n" + "=" * 60 + "\n")
    
    while True:
        try:
            user_input = input("Вы: ").strip()
            
            if not user_input:
                continue
            
            if user_input == "/exit":
                print("До свидания!")
                break
            elif user_input == "/clear":
                agent.clear_history()
                continue
            elif user_input == "/save":
                agent.save_history()
                continue
            elif user_input == "/load":
                agent.load_history()
                continue
            elif user_input == "/model":
                info = agent.get_current_model()
                print(f"\n📊 Текущая модель:")
                print(f"  Название: {info['name']}")
                print(f"  ID: {info['id']}")
                print(f"  Описание: {info['description']}")
                print(f"  Контекст: {info['context']}")
                print()
                continue
            elif user_input == "/models":
                agent.list_available_models()
                continue
            elif user_input.startswith("/switch "):
                model_key = user_input[8:].strip()
                agent.set_model(model_key)
                continue
            elif user_input.startswith("/search "):
                query = user_input[8:]
                response = agent.chat(query, use_search=True)
            else:
                response = agent.chat(user_input)
            
            print(f"\nАгент: {response}\n")
            print("-" * 60 + "\n")
            
        except KeyboardInterrupt:
            print("\n\nДо свидания!")
            break
        except Exception as e:
            print(f"Ошибка: {e}\n")


if __name__ == "__main__":
    run_cli()
