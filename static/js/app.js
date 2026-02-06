// Элементы DOM
const messageInput = document.getElementById('messageInput');
const sendBtn = document.getElementById('sendBtn');
const sendBtnText = document.getElementById('sendBtnText');
const sendBtnLoader = document.getElementById('sendBtnLoader');
const messagesDiv = document.getElementById('messages');
const clearBtn = document.getElementById('clearBtn');
const useSearchCheckbox = document.getElementById('useSearch');
const configBtn = document.getElementById('configBtn');
const configPanel = document.getElementById('configPanel');
const saveConfigBtn = document.getElementById('saveConfigBtn');
const closeConfigBtn = document.getElementById('closeConfigBtn');
const openrouterKeyInput = document.getElementById('openrouterKey');
const tavilyKeyInput = document.getElementById('tavilyKey');
const modelBtn = document.getElementById('modelBtn');
const modelPanel = document.getElementById('modelPanel');
const closeModelBtn = document.getElementById('closeModelBtn');
const modelList = document.getElementById('modelList');
const currentModelSpan = document.getElementById('modelName');

// Состояние
let isProcessing = false;
let currentModel = null;

// Загрузка списка моделей
async function loadModels() {
    try {
        const response = await fetch('/api/models');
        const data = await response.json();
        
        if (data.success) {
            currentModel = data.current;
            updateCurrentModelDisplay();
            renderModelList(data.models);
        }
    } catch (error) {
        console.error('Ошибка загрузки моделей:', error);
    }
}

// Обновление отображения текущей модели
function updateCurrentModelDisplay() {
    if (currentModel) {
        currentModelSpan.textContent = `${currentModel.name} (${currentModel.context})`;
    }
}

// Отрисовка списка моделей
function renderModelList(models) {
    modelList.innerHTML = '';
    
    models.forEach(model => {
        const modelDiv = document.createElement('div');
        modelDiv.className = `model-item ${model.is_current ? 'active' : ''}`;
        
        modelDiv.innerHTML = `
            <div class="model-item-header">
                <span class="model-item-name">${model.name}</span>
                ${model.is_current ? '<span class="model-item-badge">Текущая</span>' : ''}
            </div>
            <div class="model-item-context">Контекст: ${model.context}</div>
            <div class="model-item-description">${model.description}</div>
        `;
        
        if (!model.is_current) {
            modelDiv.addEventListener('click', () => switchModel(model.key));
        }
        
        modelList.appendChild(modelDiv);
    });
}

// Смена модели
async function switchModel(modelKey) {
    try {
        const response = await fetch('/api/switch_model', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                model_key: modelKey
            })
        });
        
        const data = await response.json();
        
        if (data.success) {
            currentModel = data.model;
            updateCurrentModelDisplay();
            await loadModels(); // Перезагружаем список
            addMessage(`✓ Модель изменена на: ${data.model.name}`, false);
        } else {
            alert(`Ошибка: ${data.error}`);
        }
    } catch (error) {
        alert(`Ошибка смены модели: ${error.message}`);
    }
}

// Добавление сообщения в чат
function addMessage(content, isUser = false) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${isUser ? 'user' : 'assistant'}`;
    
    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';
    contentDiv.textContent = content;
    
    messageDiv.appendChild(contentDiv);
    messagesDiv.appendChild(messageDiv);
    
    // Прокрутка вниз
    messagesDiv.scrollTop = messagesDiv.scrollHeight;
}

// Отправка сообщения
async function sendMessage() {
    const message = messageInput.value.trim();
    
    if (!message || isProcessing) {
        return;
    }
    
    // Добавляем сообщение пользователя
    addMessage(message, true);
    messageInput.value = '';
    
    // Блокируем интерфейс
    isProcessing = true;
    sendBtn.disabled = true;
    sendBtnText.classList.add('hidden');
    sendBtnLoader.classList.remove('hidden');
    
    try {
        const response = await fetch('/api/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                message: message,
                use_search: useSearchCheckbox.checked
            })
        });
        
        const data = await response.json();
        
        if (data.success) {
            addMessage(data.response, false);
        } else {
            addMessage(`Ошибка: ${data.error}`, false);
        }
    } catch (error) {
        addMessage(`Ошибка сети: ${error.message}`, false);
    } finally {
        // Разблокируем интерфейс
        isProcessing = false;
        sendBtn.disabled = false;
        sendBtnText.classList.remove('hidden');
        sendBtnLoader.classList.add('hidden');
    }
}

// Очистка истории
async function clearHistory() {
    if (!confirm('Вы уверены, что хотите очистить историю диалога?')) {
        return;
    }
    
    try {
        const response = await fetch('/api/clear', {
            method: 'POST'
        });
        
        const data = await response.json();
        
        if (data.success) {
            messagesDiv.innerHTML = '';
            addMessage('История диалога очищена. Начнем заново!', false);
        }
    } catch (error) {
        alert(`Ошибка: ${error.message}`);
    }
}

// Сохранение конфигурации
async function saveConfig() {
    const openrouterKey = openrouterKeyInput.value.trim();
    const tavilyKey = tavilyKeyInput.value.trim();
    
    if (!openrouterKey || !tavilyKey) {
        alert('Пожалуйста, заполните оба поля');
        return;
    }
    
    try {
        const response = await fetch('/api/config', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                openrouter_key: openrouterKey,
                tavily_key: tavilyKey
            })
        });
        
        const data = await response.json();
        
        if (data.success) {
            alert('Настройки сохранены!');
            configPanel.classList.add('hidden');
        } else {
            alert(`Ошибка: ${data.error}`);
        }
    } catch (error) {
        alert(`Ошибка: ${error.message}`);
    }
}

// Обработчики событий
sendBtn.addEventListener('click', sendMessage);

messageInput.addEventListener('keydown', (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        sendMessage();
    }
});

clearBtn.addEventListener('click', clearHistory);

configBtn.addEventListener('click', () => {
    configPanel.classList.toggle('hidden');
    modelPanel.classList.add('hidden');
});

modelBtn.addEventListener('click', () => {
    modelPanel.classList.toggle('hidden');
    configPanel.classList.add('hidden');
});

closeConfigBtn.addEventListener('click', () => {
    configPanel.classList.add('hidden');
});

closeModelBtn.addEventListener('click', () => {
    modelPanel.classList.add('hidden');
});

saveConfigBtn.addEventListener('click', saveConfig);

// Загрузка моделей при старте
loadModels();

// Автофокус на поле ввода
messageInput.focus();
