from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
import os
from datetime import datetime
import json

app = Flask(__name__)
CORS(app)

# Configurações do ClickUp (via variáveis de ambiente)
CLICKUP_API_KEY = os.environ.get('CLICKUP_API_KEY', '')
CLICKUP_LIST_ID = os.environ.get('CLICKUP_LIST_ID', '')  # ID da lista onde as tarefas serão criadas

# Headers padrão para ClickUp API
CLICKUP_HEADERS = {
    'Authorization': CLICKUP_API_KEY,
    'Content-Type': 'application/json'
}

@app.route('/', methods=['GET'])
def home():
    """Endpoint de health check"""
    return jsonify({
        'status': 'online',
        'service': 'VTR Cautelar - ClickUp Integration API',
        'version': '1.0.0',
        'endpoints': {
            '/create-task': 'POST - Criar tarefa no ClickUp',
            '/create-content-tasks': 'POST - Criar múltiplas tarefas de conteúdo',
            '/get-lists': 'GET - Listar todas as listas disponíveis',
            '/get-tasks': 'GET - Listar tarefas de uma lista'
        }
    }), 200

@app.route('/create-task', methods=['POST'])
def create_task():
    """
    Cria uma tarefa simples no ClickUp
    
    Body esperado:
    {
        "name": "Nome da tarefa",
        "description": "Descrição detalhada",
        "priority": 1-4 (1=urgente, 4=baixa),
        "due_date": "timestamp ou null",
        "tags": ["tag1", "tag2"],
        "assignees": [user_id]
    }
    """
    try:
        data = request.json
        
        # Validação básica
        if not data.get('name'):
            return jsonify({'error': 'Nome da tarefa é obrigatório'}), 400
        
        # Monta payload para ClickUp
        clickup_task = {
            'name': data['name'],
            'description': data.get('description', ''),
            'priority': data.get('priority', 3),
            'due_date': data.get('due_date'),
            'tags': data.get('tags', []),
            'status': 'to do'
        }
        
        if data.get('assignees'):
            clickup_task['assignees'] = data['assignees']
        
        # Faz request para ClickUp API
        response = requests.post(
            f'https://api.clickup.com/api/v2/list/{CLICKUP_LIST_ID}/task',
            headers=CLICKUP_HEADERS,
            json=clickup_task
        )
        
        if response.status_code == 200:
            task_data = response.json()
            return jsonify({
                'success': True,
                'message': 'Tarefa criada com sucesso!',
                'task_id': task_data['id'],
                'task_url': task_data['url'],
                'task_name': task_data['name']
            }), 200
        else:
            return jsonify({
                'success': False,
                'error': 'Erro ao criar tarefa no ClickUp',
                'details': response.text
            }), response.status_code
            
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/create-content-tasks', methods=['POST'])
def create_content_tasks():
    """
    Cria múltiplas tarefas de conteúdo de uma vez
    
    Body esperado:
    {
        "week": "Semana 1",
        "content_items": [
            {
                "day": "Segunda",
                "type": "Reel",
                "title": "Título do conteúdo",
                "description": "Roteiro completo",
                "time": "09h",
                "priority": 2
            }
        ]
    }
    """
    try:
        data = request.json
        week = data.get('week', 'Semana 1')
        content_items = data.get('content_items', [])
        
        if not content_items:
            return jsonify({'error': 'Nenhum item de conteúdo fornecido'}), 400
        
        created_tasks = []
        errors = []
        
        for item in content_items:
            task_name = f"[{item['type']}] {item['day']} {item['time']} - {item['title']}"
            
            clickup_task = {
                'name': task_name,
                'description': f"""
**DIA:** {item['day']}
**HORÁRIO:** {item['time']}
**TIPO:** {item['type']}

---

**ROTEIRO/DESCRIÇÃO:**

{item['description']}

---

**COPY:** 
{item.get('copy', 'Ver descrição acima')}

---

**HASHTAGS:**
{item.get('hashtags', '#carrosusados #vistoriaveicular #vtrcautelar')}
                """,
                'priority': item.get('priority', 3),
                'tags': [week, item['day'], item['type'], 'VTR Cautelar'],
                'status': 'to do'
            }
            
            response = requests.post(
                f'https://api.clickup.com/api/v2/list/{CLICKUP_LIST_ID}/task',
                headers=CLICKUP_HEADERS,
                json=clickup_task
            )
            
            if response.status_code == 200:
                task_data = response.json()
                created_tasks.append({
                    'name': task_name,
                    'id': task_data['id'],
                    'url': task_data['url']
                })
            else:
                errors.append({
                    'item': task_name,
                    'error': response.text
                })
        
        return jsonify({
            'success': True,
            'message': f'{len(created_tasks)} tarefas criadas com sucesso!',
            'created_tasks': created_tasks,
            'errors': errors if errors else None
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/get-lists', methods=['GET'])
def get_lists():
    """Lista todas as listas do workspace"""
    try:
        team_id = os.environ.get('CLICKUP_TEAM_ID', '')
        
        response = requests.get(
            f'https://api.clickup.com/api/v2/team/{team_id}/space',
            headers=CLICKUP_HEADERS
        )
        
        if response.status_code == 200:
            return jsonify(response.json()), 200
        else:
            return jsonify({'error': response.text}), response.status_code
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/get-tasks', methods=['GET'])
def get_tasks():
    """Lista tarefas de uma lista"""
    try:
        list_id = request.args.get('list_id', CLICKUP_LIST_ID)
        
        response = requests.get(
            f'https://api.clickup.com/api/v2/list/{list_id}/task',
            headers=CLICKUP_HEADERS
        )
        
        if response.status_code == 200:
            tasks = response.json()
            simplified_tasks = []
            
            for task in tasks.get('tasks', []):
                simplified_tasks.append({
                    'id': task['id'],
                    'name': task['name'],
                    'status': task['status']['status'],
                    'url': task['url'],
                    'priority': task.get('priority', {}).get('priority', 'none')
                })
            
            return jsonify({
                'success': True,
                'count': len(simplified_tasks),
                'tasks': simplified_tasks
            }), 200
        else:
            return jsonify({'error': response.text}), response.status_code
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/create-marketing-calendar', methods=['POST'])
def create_marketing_calendar():
    """
    Cria calendário completo de marketing com todas as tarefas da semana
    
    Body esperado:
    {
        "week_name": "Semana de Lançamento",
        "start_date": "2025-01-01",
        "days": {
            "monday": [...content items...],
            "tuesday": [...content items...],
            ...
        }
    }
    """
    try:
        data = request.json
        week_name = data.get('week_name', 'Semana de Marketing')
        
        all_tasks = []
        
        day_names = {
            'monday': 'Segunda-feira',
            'tuesday': 'Terça-feira',
            'wednesday': 'Quarta-feira',
            'thursday': 'Quinta-feira',
            'friday': 'Sexta-feira',
            'saturday': 'Sábado',
            'sunday': 'Domingo'
        }
        
        for day_key, day_name in day_names.items():
            content_items = data.get('days', {}).get(day_key, [])
            
            for item in content_items:
                all_tasks.append({
                    'day': day_name,
                    'type': item['type'],
                    'title': item['title'],
                    'description': item['description'],
                    'time': item.get('time', '09h'),
                    'priority': item.get('priority', 3),
                    'copy': item.get('copy', ''),
                    'hashtags': item.get('hashtags', '')
                })
        
        # Usa a função de criar múltiplas tarefas
        result = create_content_tasks_internal(week_name, all_tasks)
        
        return jsonify(result), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

def create_content_tasks_internal(week, content_items):
    """Função interna para criar tarefas (reutilizável)"""
    created_tasks = []
    errors = []
    
    for item in content_items:
        task_name = f"[{item['type']}] {item['day']} {item['time']} - {item['title']}"
        
        clickup_task = {
            'name': task_name,
            'description': f"""
**DIA:** {item['day']}
**HORÁRIO:** {item['time']}
**TIPO:** {item['type']}

---

**ROTEIRO/DESCRIÇÃO:**

{item['description']}

---

**COPY:** 
{item.get('copy', 'Ver descrição acima')}

---

**HASHTAGS:**
{item.get('hashtags', '#carrosusados #vistoriaveicular #vtrcautelar')}
            """,
            'priority': item.get('priority', 3),
            'tags': [week, item['day'], item['type'], 'VTR Cautelar'],
            'status': 'to do'
        }
        
        response = requests.post(
            f'https://api.clickup.com/api/v2/list/{CLICKUP_LIST_ID}/task',
            headers=CLICKUP_HEADERS,
            json=clickup_task
        )
        
        if response.status_code == 200:
            task_data = response.json()
            created_tasks.append({
                'name': task_name,
                'id': task_data['id'],
                'url': task_data['url']
            })
        else:
            errors.append({
                'item': task_name,
                'error': response.text
            })
    
    return {
        'success': True,
        'message': f'{len(created_tasks)} tarefas criadas com sucesso!',
        'created_tasks': created_tasks,
        'errors': errors if errors else None
    }

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
