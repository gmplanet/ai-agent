"""
Web interface for AI Agent using Flask
"""

from flask import Flask, render_template, request, jsonify, session
from ai_agent import AIAgent
import os
import secrets
from dotenv import load_dotenv
import config

# Загрузка .env
load_dotenv()

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)

# Хранилище агентов для каждой сессии
agents = {}


def get_agent():
    """Получить или создать агента для текущей сессии"""
    session_id = session.get('session_id')
    if not session_id:
        session_id = secrets.token_hex(16)
        session['session_id'] = session_id
    
    if session_id not in agents:
        openrouter_key = os.getenv("OPENROUTER_API_KEY", "")
        tavily_key = os.getenv("TAVILY_API_KEY", "")
        agents[session_id] = AIAgent(openrouter_key, tavily_key)
    
    return agents[session_id]


@app.route('/')
def index():
    """Главная страница"""
    return render_template('index.html')


@app.route('/api/chat', methods=['POST'])
def chat():
    """API endpoint для отправки сообщений"""
    try:
        data = request.json
        message = data.get('message', '').strip()
        use_search = data.get('use_search', False)
        
        if not message:
            return jsonify({'error': 'Пустое сообщение'}), 400
        
        agent = get_agent()
        response = agent.chat(message, use_search=use_search)
        
        return jsonify({
            'response': response,
            'model': agent.get_current_model(),
            'success': True
        })
    except Exception as e:
        return jsonify({
            'error': str(e),
            'success': False
        }), 500


@app.route('/api/clear', methods=['POST'])
def clear_history():
    """Очистить историю диалога"""
    try:
        agent = get_agent()
        agent.clear_history()
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'error': str(e), 'success': False}), 500


@app.route('/api/config', methods=['POST'])
def update_config():
    """Обновить API ключи"""
    try:
        data = request.json
        openrouter_key = data.get('openrouter_key', '').strip()
        tavily_key = data.get('tavily_key', '').strip()
        model_key = data.get('model_key', '').strip()
        
        session_id = session.get('session_id')
        if session_id:
            agent = AIAgent(openrouter_key, tavily_key)
            if model_key:
                agent.set_model(model_key)
            agents[session_id] = agent
        
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'error': str(e), 'success': False}), 500


@app.route('/api/models', methods=['GET'])
def get_models():
    """Получить список доступных моделей"""
    try:
        agent = get_agent()
        current_model = agent.get_current_model()
        
        # Преобразуем модели для фронтенда
        models = []
        for key, model_data in config.AVAILABLE_MODELS.items():
            models.append({
                'key': key,
                'id': model_data['id'],
                'name': model_data['name'],
                'description': model_data['description'],
                'context': model_data['context'],
                'is_current': model_data['id'] == current_model['id']
            })
        
        return jsonify({
            'models': models,
            'current': current_model,
            'success': True
        })
    except Exception as e:
        return jsonify({'error': str(e), 'success': False}), 500


@app.route('/api/switch_model', methods=['POST'])
def switch_model():
    """Сменить модель"""
    try:
        data = request.json
        model_key = data.get('model_key', '').strip()
        
        if not model_key:
            return jsonify({'error': 'Не указана модель'}), 400
        
        agent = get_agent()
        agent.set_model(model_key)
        
        return jsonify({
            'success': True,
            'model': agent.get_current_model()
        })
    except Exception as e:
        return jsonify({'error': str(e), 'success': False}), 500


if __name__ == '__main__':
    print("\n" + "=" * 60)
    print("AI АГЕНТ - ВЕБ ИНТЕРФЕЙС")
    print("=" * 60)
    
    # Проверяем .env файл
    if not os.path.exists(".env"):
        print("\n⚠️  ВНИМАНИЕ: Файл .env не найден!")
        print("Создайте файл .env на основе .env.example")
    
    # Получаем настройки из конфига или .env
    host = os.getenv("WEB_HOST", config.WEB_SERVER["host"])
    port = int(os.getenv("WEB_PORT", config.WEB_SERVER["port"]))
    debug = config.WEB_SERVER["debug"]
    
    print(f"\nСервер запущен на: http://localhost:{port}")
    print("Откройте браузер и перейдите по этому адресу\n")
    print("=" * 60 + "\n")
    
    app.run(debug=debug, host=host, port=port)
