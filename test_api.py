"""
Exemplos de uso da API ClickUp Integration

Execute este script para testar os endpoints localmente
"""

import requests
import json

# URL da sua API (altere após deploy no Render)
API_URL = "http://localhost:5000"  # Local
# API_URL = "https://vtr-cautelar-clickup-api.onrender.com"  # Produção

def test_health_check():
    """Testa se a API está online"""
    print("\n🔍 Testando Health Check...")
    response = requests.get(f"{API_URL}/")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")

def create_single_task():
    """Cria uma tarefa simples"""
    print("\n📝 Criando tarefa única...")
    
    task_data = {
        "name": "Criar Reel sobre Hilux roubada",
        "description": """
        ROTEIRO:
        - Hook: "Ele ia perder 80 mil..."
        - Desenvolvimento: História da Hilux
        - Revelação: Chassi adulterado
        - CTA: Seguir @vtrcautelar
        """,
        "priority": 1,  # 1=Urgente, 2=Alta, 3=Normal, 4=Baixa
        "tags": ["Reel", "Segunda-feira", "Viral"]
    }
    
    response = requests.post(
        f"{API_URL}/create-task",
        json=task_data,
        headers={'Content-Type': 'application/json'}
    )
    
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")

def create_week_content():
    """Cria calendário de conteúdo da semana"""
    print("\n📅 Criando conteúdo da semana...")
    
    week_data = {
        "week": "Semana de Lançamento",
        "content_items": [
            {
                "day": "Segunda-feira",
                "type": "Reel",
                "title": "Caso da Hilux - 80 mil salvos",
                "description": "História real impactante sobre chassi adulterado",
                "time": "09h",
                "priority": 1,
                "copy": "🚨 HISTÓRIA REAL QUE ACONTECEU SEMANA PASSADA...",
                "hashtags": "#hilux #carrosusados #golpe #vistoria"
            },
            {
                "day": "Segunda-feira",
                "type": "Reel",
                "title": "3 lugares que escondem batidas",
                "description": "Tutorial educativo rápido",
                "time": "14h",
                "priority": 2,
                "copy": "🚨 SALVA ESSE VÍDEO antes de ver qualquer carro!",
                "hashtags": "#dicasautomotivas #carrosusados #batida"
            },
            {
                "day": "Segunda-feira",
                "type": "Carrossel",
                "title": "8 golpes ao comprar usado",
                "description": "Carrossel educativo com 8 slides",
                "time": "15h",
                "priority": 2,
                "copy": "💰 Golpes que podem custar seu sonho...",
                "hashtags": "#golpes #carrosusados #alerta"
            },
            {
                "day": "Terça-feira",
                "type": "Reel",
                "title": "5 carros que vendedor tem medo",
                "description": "Lista polêmica de carros problemáticos",
                "time": "08h",
                "priority": 1,
                "copy": "🚨 Vendedores ODEIAM quando você pede vistoria...",
                "hashtags": "#ecosport #renegade #civic #golpe"
            },
            {
                "day": "Terça-feira",
                "type": "Reel",
                "title": "História da família - 35 mil",
                "description": "História emocional de família que quase perdeu tudo",
                "time": "13h",
                "priority": 1,
                "copy": "😭 Esse caso mexeu comigo...",
                "hashtags": "#historiareal #familia #emocao"
            }
        ]
    }
    
    response = requests.post(
        f"{API_URL}/create-content-tasks",
        json=week_data,
        headers={'Content-Type': 'application/json'}
    )
    
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")

def list_tasks():
    """Lista todas as tarefas"""
    print("\n📋 Listando tarefas...")
    
    response = requests.get(f"{API_URL}/get-tasks")
    
    print(f"Status: {response.status_code}")
    data = response.json()
    
    if data.get('success'):
        print(f"\n✅ Total de tarefas: {data['count']}")
        for task in data['tasks']:
            print(f"\n- {task['name']}")
            print(f"  Status: {task['status']}")
            print(f"  URL: {task['url']}")

if __name__ == "__main__":
    print("="*60)
    print("🚀 VTR CAUTELAR - CLICKUP API TEST")
    print("="*60)
    
    # Executa os testes
    try:
        test_health_check()
        input("\n⏸️  Pressione ENTER para criar tarefa única...")
        
        create_single_task()
        input("\n⏸️  Pressione ENTER para criar conteúdo da semana...")
        
        create_week_content()
        input("\n⏸️  Pressione ENTER para listar tarefas...")
        
        list_tasks()
        
        print("\n✅ Todos os testes concluídos!")
        
    except requests.exceptions.ConnectionError:
        print("\n❌ ERRO: Não foi possível conectar à API")
        print("Certifique-se que a API está rodando!")
    except Exception as e:
        print(f"\n❌ ERRO: {str(e)}")
