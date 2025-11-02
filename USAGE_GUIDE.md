# 🎯 GUIA DE USO: CLAUDE + CLICKUP INTEGRATION

## Como usar a integração após o deploy

---

## 🚀 FLUXO COMPLETO

```
1. Você pede algo no Claude Chat
   ↓
2. Claude identifica que precisa criar tarefas
   ↓
3. Claude chama a API no Render
   ↓
4. API cria tarefas no ClickUp
   ↓
5. Você recebe confirmação com links
```

---

## 💬 COMANDOS QUE VOCÊ PODE USAR NO CHAT

### 1. Criar Tarefa Única

**Você diz:**
```
Cria uma tarefa no ClickUp:
- Gravar Reel sobre a história da Hilux roubada
- Prioridade: Urgente
- Agendar para segunda-feira às 9h
```

**Claude faz:**
- Chama a API `/create-task`
- Cria a tarefa formatada
- Retorna link do ClickUp

---

### 2. Criar Calendário Semanal Completo

**Você diz:**
```
Cria todas as tarefas de conteúdo da Semana 1 
de lançamento no ClickUp, usando o planejamento 
que fizemos antes
```

**Claude faz:**
- Pega todos os Reels, Carrosséis e Stories
- Formata cada um como tarefa
- Cria em batch no ClickUp
- Retorna lista de links

---

### 3. Criar Tarefas Específicas do Dia

**Você diz:**
```
Cria as tarefas de segunda-feira no ClickUp:
- Reel da manhã (09h)
- Carrossel da tarde (15h)
- Stories do dia todo
```

**Claude faz:**
- Extrai informações dos roteiros
- Cria 3 tarefas separadas
- Adiciona tags adequadas

---

### 4. Atualizar/Adicionar Tarefas

**Você diz:**
```
Adiciona mais uma tarefa para quarta-feira:
Reel sobre equipamentos de vistoria, 
postar às 19h, prioridade alta
```

**Claude faz:**
- Cria nova tarefa
- Mantém consistência com outras

---

## 🏷️ SISTEMA DE TAGS AUTOMÁTICO

Cada tarefa criada recebe tags:

- **Semana:** "Semana 1", "Semana 2", etc
- **Dia:** "Segunda-feira", "Terça-feira", etc
- **Tipo:** "Reel", "Carrossel", "Stories"
- **Marca:** "VTR Cautelar"

Exemplo de tarefa criada:
```
Nome: [Reel] Segunda-feira 09h - Caso da Hilux

Tags: Semana de Lançamento, Segunda-feira, Reel, VTR Cautelar

Descrição:
**DIA:** Segunda-feira
**HORÁRIO:** 09h
**TIPO:** Reel

---

**ROTEIRO:**
[roteiro completo aqui]

---

**COPY:**
[legenda aqui]

---

**HASHTAGS:**
#hilux #carrosusados #golpe
```

---

## 📊 VISUALIZANDO NO CLICKUP

### Board View (Kanban)
Agrupe por:
- **Status:** To Do → In Progress → Done
- **Tags:** Veja todas de "Reel" juntas
- **Assignee:** Atribua para equipe

### List View
Ordene por:
- **Due Date:** Veja ordem cronológica
- **Priority:** Veja urgentes primeiro
- **Tags:** Filtre por dia da semana

### Calendar View
- Veja tudo no calendário
- Arraste para reorganizar datas
- Visualize carga de trabalho

---

## 🎨 FLUXO DE TRABALHO SUGERIDO

### Segunda-feira (Planejamento)
```
Você no Chat:
"Cria o calendário completo da semana no ClickUp"

Claude:
✅ 21 tarefas criadas
📋 Links de todas as tarefas
🎯 Pronto para execução
```

### Terça a Domingo (Execução)
1. Abra ClickUp de manhã
2. Veja tarefas do dia em "To Do"
3. Mova para "In Progress" ao começar
4. Execute (grave, edite, poste)
5. Mova para "Done" ao concluir
6. Repeat! 🔄

### Análise (Fim de semana)
```
Você no Chat:
"Lista todas as tarefas concluídas da semana"

Claude:
📊 15 de 21 tarefas concluídas
✅ Taxa: 71%
📈 Sugestões de melhoria...
```

---

## 🔔 NOTIFICAÇÕES

Configure no ClickUp:
1. Settings → Notifications
2. Ative:
   - ✅ Task assigned to you
   - ✅ Task due date approaching
   - ✅ Task status changed
3. Escolha canal:
   - Email
   - Push (app mobile)
   - Slack/Discord (se integrado)

---

## 👥 TRABALHO EM EQUIPE

Se você tiver equipe:

**Você no Chat:**
```
Cria tarefa "Editar Reel da Hilux" 
e atribui para o editor

User ID do editor: 12345678
```

**Claude:**
- Cria tarefa
- Atribui automaticamente
- Editor recebe notificação

---

## 📈 MÉTRICAS E RELATÓRIOS

**Você no Chat:**
```
Quantas tarefas temos pendentes?
Qual a taxa de conclusão desta semana?
```

**Claude:**
- Consulta API
- Calcula métricas
- Retorna insights

---

## 🔄 AUTOMAÇÕES FUTURAS

### Fase 2 (próximas features):

1. **Webhooks**
   - ClickUp notifica quando tarefa é concluída
   - Claude atualiza métricas automaticamente

2. **Recorrência**
   - "Cria esse conteúdo toda segunda-feira às 9h"
   - Sistema cria automaticamente

3. **Templates**
   - "Usa template 'Reel Viral' para criar tarefa"
   - Padrões pré-definidos

4. **Analytics**
   - "Qual tipo de conteúdo demora mais?"
   - "Quem completa tarefas mais rápido?"

---

## 🆘 TROUBLESHOOTING

### "API não responde"
```
Você: A API está funcionando?
Claude: [testa endpoint de health check]
        ✅ Online ou ❌ Offline + detalhes
```

### "Tarefa não foi criada"
```
Você: Por que a tarefa não foi criada?
Claude: [analisa erro]
        - Verifica credenciais
        - Testa conexão
        - Sugere correção
```

### "Quero deletar tarefas"
```
Você: Deleta todas as tarefas de teste
Claude: [implementar endpoint DELETE]
        ✅ 5 tarefas deletadas
```

---

## 🎓 EXEMPLOS PRÁTICOS

### Exemplo 1: Planejamento Completo
```
Você:
"Vamos planejar a Semana 2 de conteúdo. 
Foca em casos reais e equipamentos.
Depois cria tudo no ClickUp."

Claude:
1. Cria planejamento [mostra roteiros]
2. Você aprova
3. Claude cria 18 tarefas no ClickUp
4. Você recebe links organizados
```

### Exemplo 2: Ajuste Rápido
```
Você:
"Mudança de planos! Troca o Reel de 
quinta-feira por um sobre Porsche.
Atualiza no ClickUp."

Claude:
✅ Tarefa antiga marcada como cancelada
✅ Nova tarefa criada
📋 Link da nova tarefa
```

### Exemplo 3: Review Semanal
```
Você:
"Como foi a semana? Quantas tarefas 
completamos vs planejado?"

Claude:
📊 Semana 1 Review:
   - Planejado: 21 tarefas
   - Concluído: 18 tarefas (85%)
   - Pendente: 3 tarefas
   
📈 Insights:
   - Reels: 100% completos ✅
   - Stories: 80% completos
   - Carrosséis: 66% completos
   
💡 Sugestão: 
   Carrosséis demoram mais que esperado.
   Ajustar tempo ou reduzir frequência?
```

---

## 🎯 PRÓXIMOS PASSOS

1. ✅ Deploy da API no Render
2. ✅ Testar criação de tarefa
3. ✅ Criar primeira semana completa
4. 🔄 Refinar processo baseado no uso real
5. 🔄 Adicionar features baseado em feedback

---

## 💡 DICAS PRO

1. **Use prioridades:**
   - Urgente (1): Conteúdo viral, horário fixo
   - Alta (2): Conteúdo importante
   - Normal (3): Maioria do conteúdo
   - Baixa (4): Ideias/backlog

2. **Organize por status:**
   - To Do: Ainda não começou
   - In Progress: Gravando/editando
   - Review: Aguardando aprovação
   - Done: Publicado

3. **Use subtarefas:**
   - Tarefa: "Reel Hilux"
   - Subtarefas: "Gravar", "Editar", "Copy", "Postar"

4. **Deixe comentários:**
   - Ideias de melhoria
   - Performance do post
   - Lições aprendidas

---

**Pronto para começar?** 🚀

Primeiro passo: Deploy da API no Render
Segundo passo: "Claude, cria a primeira tarefa de teste no ClickUp!"
