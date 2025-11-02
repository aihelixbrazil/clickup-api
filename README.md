# 🚀 VTR Cautelar - ClickUp Integration API

API Flask para integração entre Claude Chat e ClickUp, permitindo criar tarefas de marketing automaticamente.

---

## 📋 PRÉ-REQUISITOS

1. **Conta no ClickUp** (gratuita ou paga)
2. **Conta no Render** (gratuita) - https://render.com
3. **API Key do ClickUp**

---

## 🔑 PASSO 1: OBTER CREDENCIAIS DO CLICKUP

### 1.1. API Key

1. Acesse https://app.clickup.com/settings/apps
2. Clique em "Generate" ou "Apps"
3. Crie uma nova API Key
4. Copie e guarde (começa com `pk_`)

### 1.2. List ID (ID da Lista)

1. Abra o ClickUp
2. Crie um Space chamado "VTR Cautelar Marketing"
3. Dentro dele, crie uma List chamada "Conteúdo Social Media"
4. Abra a lista no navegador
5. Na URL, copie o número depois de `/list/`:
   ```
   https://app.clickup.com/123456/v/li/901234567
                                         ^^^^^^^^^
                                         Este é o LIST_ID
   ```

### 1.3. Team ID (ID do Time)

1. Acesse https://app.clickup.com/settings/workspace
2. Na URL, o número após `/` é seu Team ID:
   ```
   https://app.clickup.com/123456/settings/workspace
                            ^^^^^^
                            Team ID
   ```

---

## 🚀 PASSO 2: DEPLOY NO RENDER

### 2.1. Criar conta no Render

1. Acesse https://render.com
2. Crie conta gratuita (pode usar GitHub)

### 2.2. Criar novo Web Service

1. No dashboard do Render, clique em "New +"
2. Selecione "Web Service"
3. Escolha "Build and deploy from a Git repository"

### 2.3. Conectar repositório

**OPÇÃO A: Usar GitHub (Recomendado)**

1. Crie repositório no GitHub
2. Faça upload dos arquivos desta pasta
3. Conecte o Render ao seu GitHub
4. Selecione o repositório

**OPÇÃO B: Deploy manual**

1. Selecione "Public Git repository"
2. Cole a URL do repositório público

### 2.4. Configurar Web Service

Preencha os campos:

- **Name:** `vtr-cautelar-clickup-api` (ou qualquer nome)
- **Region:** `Oregon (US West)` (mais rápido para Brasil)
- **Branch:** `main`
- **Runtime:** `Python 3`
- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `gunicorn app:app`
- **Instance Type:** `Free`

### 2.5. Adicionar Environment Variables

Na seção "Environment", clique em "Add Environment Variable" e adicione:

```
CLICKUP_API_KEY = pk_sua_key_aqui
CLICKUP_LIST_ID = 901234567
CLICKUP_TEAM_ID = 123456
```

### 2.6. Deploy

1. Clique em "Create Web Service"
2. Aguarde o deploy (2-3 minutos)
3. Quando ficar verde, está pronto! 🎉

### 2.7. Testar

1. Copie a URL do seu serviço (exemplo: `https://vtr-cautelar-clickup-api.onrender.com`)
2. Acesse a URL no navegador
3. Você deve ver:
   ```json
   {
     "status": "online",
     "service": "VTR Cautelar - ClickUp Integration API",
     ...
   }
   ```

---

## 📡 ENDPOINTS DISPONÍVEIS

### 1. Health Check
```
GET /
```
Verifica se a API está online.

### 2. Criar Tarefa Simples
```
POST /create-task
Content-Type: application/json

{
  "name": "Criar Reel sobre Hilux",
  "description": "Roteiro: ...",
  "priority": 2,
  "tags": ["Reel", "Segunda"]
}
```

### 3. Criar Múltiplas Tarefas de Conteúdo
```
POST /create-content-tasks
Content-Type: application/json

{
  "week": "Semana 1",
  "content_items": [
    {
      "day": "Segunda",
      "type": "Reel",
      "title": "Caso da Hilux",
      "description": "Roteiro completo...",
      "time": "09h",
      "priority": 2,
      "copy": "Legenda...",
      "hashtags": "#carros #vistoria"
    }
  ]
}
```

### 4. Listar Listas
```
GET /get-lists
```

### 5. Listar Tarefas
```
GET /get-tasks?list_id=123456789
```

---

## 🔧 USO NO CLAUDE CHAT

Depois do deploy, você pode usar assim:

**Exemplo 1: Criar tarefa única**
```
Crie uma tarefa no ClickUp:
- Nome: Gravar Reel sobre EcoSport
- Descrição: Reel sobre problemas do câmbio
- Prioridade: Alta
- Tags: Reel, Urgente
```

**Exemplo 2: Criar calendário da semana**
```
Crie todas as tarefas da Semana 1 de marketing no ClickUp
```

E eu vou usar a API para criar automaticamente! 🚀

---

## 🧪 TESTAR LOCALMENTE

1. Clone este repositório
2. Instale dependências:
   ```bash
   pip install -r requirements.txt
   ```
3. Crie arquivo `.env` com suas credenciais
4. Execute:
   ```bash
   python app.py
   ```
5. Acesse: `http://localhost:5000`

---

## 🐛 TROUBLESHOOTING

### Erro: "Authorization required"
- Verifique se a API Key está correta
- Certifique-se que começa com `pk_`

### Erro: "List not found"
- Verifique o List ID
- Certifique-se que você tem acesso à lista

### Deploy falhou no Render
- Verifique os logs no dashboard do Render
- Certifique-se que todos os arquivos foram commitados

### API não responde
- Render free tier "dorme" após inatividade
- Primeira requisição pode demorar 30s

---

## 📚 RECURSOS

- [ClickUp API Docs](https://clickup.com/api)
- [Render Docs](https://render.com/docs)
- [Flask Docs](https://flask.palletsprojects.com/)

---

## 🎯 PRÓXIMOS PASSOS

1. ✅ Deploy da API
2. ✅ Testar endpoints
3. ✅ Criar primeira tarefa via Claude
4. 🔄 Automatizar calendário semanal completo
5. 🔄 Adicionar webhooks (notificações)

---

## 🤝 SUPORTE

Criado para **VTR Cautelar** 🚗
Integração Claude + ClickUp para automação de marketing

Dúvidas? Pergunte no chat! 💬
