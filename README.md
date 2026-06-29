# Avaliação 4 - Sistema Multi-Agente de Ensino com IA.

## Descrição

Este projeto implementa uma plataforma digital de ensino baseada em uma arquitetura **Multi-Agente** utilizando Inteligência Artificial.

O sistema simula uma escola digital onde cada disciplina é representada por um agente especialista, enquanto um agente orquestrador é responsável por analisar cada mensagem enviada pelo aluno, identificar sua intenção e encaminhar a solicitação ao agente mais adequado.

Além do ensino personalizado, a plataforma controla:

- Cadastro e matrícula de alunos;
- Histórico de conversas;
- Memória contextual por disciplina;
- Controle de progresso;
- Conclusão de tópicos;
- Geração automática de avaliações;
- Correção automática utilizando IA;
- Registro de notas e feedbacks.

---

# Tecnologias Utilizadas

- Python
- LangChain
- LangGraph
- OpenAI API
- PostgreSQL
- Psycopg
- Python Dotenv

---

# Arquitetura do Sistema

```
                 Aluno
                   │
                   ▼
          Agente Orquestrador
                   │
      ┌────────────┼─────────────┐
      │            │             │
      ▼            ▼             ▼
 Secretário   Agentes       Avaliador
              Especialistas
                   │
   ┌─────────┬──────────┬──────────┬──────────┐
   ▼         ▼          ▼          ▼
Python   Banco de   Algoritmos  Engenharia
          Dados      de Software
                   │
                   ▼
              PostgreSQL
```

O workflow da aplicação é controlado pelo **LangGraph**, que mantém todo o estado da conversa durante a execução do sistema.

---

# Agentes Implementados

## Agente Orquestrador

Responsável por:

- Receber todas as mensagens do aluno;
- Identificar a intenção da solicitação;
- Selecionar o agente responsável;
- Controlar a disciplina atualmente ativa;
- Gerenciar a navegação entre disciplinas;
- Controlar o fluxo do workflow.

---

## Agente Secretário

Responsável pelas operações administrativas da plataforma.

### Funcionalidades

- Cadastro de alunos;
- Matrícula em disciplinas;
- Cancelamento de matrícula;
- Consulta de progresso;
- Consulta de avaliações;
- Consulta do histórico acadêmico;
- Listagem das disciplinas matriculadas.

---

## Agentes Especialistas

Cada disciplina possui um agente exclusivo responsável pelo ensino.

### Python

Conteúdos abordados:

- Variáveis
- Tipos de Dados
- Estruturas Condicionais
- Laços de Repetição
- Funções
- Classes
- Programação Orientada a Objetos

---

### Banco de Dados

Conteúdos abordados:

- SQL
- PostgreSQL
- SELECT
- INSERT
- UPDATE
- DELETE
- JOIN
- Modelagem Relacional
- Normalização

---

### Algoritmos

Conteúdos abordados:

- Algoritmos
- Estruturas Condicionais
- Laços de Repetição
- Vetores
- Matrizes
- Pilhas
- Filas
- Árvores
- Busca
- Ordenação

---

### Engenharia de Software

Conteúdos abordados:

- UML
- Requisitos
- Casos de Uso
- Arquitetura
- Scrum
- Kanban
- Testes de Software

---

##  Agente Avaliador

Responsável por:

- Detectar avaliações pendentes;
- Corrigir automaticamente as respostas utilizando IA;
- Gerar nota;
- Produzir feedback detalhado;
- Registrar o resultado no banco de dados.

---

# Workflow da Plataforma

```
Aluno

↓

Orquestrador

↓

Especialista da disciplina

↓

Conclusão do tópico

↓

Criação automática da avaliação

↓

Resposta do aluno

↓

Agente Avaliador

↓

Correção automática

↓

Persistência dos resultados
```

---

# Funcionalidades

O sistema permite:

- Conversação contextual;
- Memória separada por disciplina;
- Histórico persistente;
- Controle de progresso;
- Matrícula em disciplinas;
- Conclusão de tópicos;
- Geração automática de avaliações;
- Correção automática das respostas;
- Consulta de avaliações;
- Consulta de progresso.

---

# Memória

O sistema utiliza dois níveis de memória.

## Memória Global

Mantém o histórico geral das conversas do aluno durante toda a utilização da plataforma.

## Memória por Disciplina

Cada agente especialista mantém uma memória independente contendo:

- Histórico da disciplina;
- Contexto recente;
- Progresso do aluno;
- Avaliações anteriores.

---

# Persistência de Dados

Todas as informações ficam armazenadas no PostgreSQL.

## Principais tabelas

- aluno
- materia
- topico
- topico_aluno
- matricula
- avaliacao
- historico_conversa

---

# Controle de Progresso

O sistema registra automaticamente:

- tópicos concluídos;
- percentual de conclusão;
- notas;
- feedbacks;
- histórico de avaliações.

Fluxo:

```
Aluno

↓

Concluir tópico

↓

Registrar conclusão

↓

Criar avaliação

↓

Responder avaliação

↓

Correção automática

↓

Salvar nota

↓

Salvar feedback
```

---

# Regra de Negócio

A plataforma impede que o aluno troque de disciplina antes de concluir pelo menos um tópico da disciplina atualmente ativa.

Essa regra garante uma navegação pedagógica consistente durante o aprendizado.

---

# Estrutura do Projeto

```
Projeto/

├── agents/
│   ├── orchestrator.py
│   ├── secretary_agent.py
│   ├── specialist_agent.py
│   ├── python_agent.py
│   ├── banco_agent.py
│   ├── algoritmos_agent.py
│   ├── engenharia_agent.py
│   └── avaliador_agent.py
│
├── workflows/
│   └── graph.py
│
├── tools/
│   ├── aluno_tools.py
│   ├── matricula_tools.py
│   ├── topico_tools.py
│   ├── avaliacao_tools.py
│   ├── conversa_tools.py
│   ├── finalizar_topico.py
│
├── memory/
│   └── memory_manager.py
│
├── database/
│   └── connection.py
│
├── testes/
│
├── main.py
├── requirements.txt
└── README.md
```

---

# Como Executar

## 1. Instale as dependências

```bash
pip install -r requirements.txt
```

## 2. Configure a variável de ambiente

Crie um arquivo `.env` contendo:

```env
OPENAI_API_KEY=sua_chave_da_openai
```

## 3. Execute o sistema

```bash
python main.py
```

---

# 💬 Exemplos de Uso

### Explicar um conteúdo

```text
Aluno:
Explique funções em Python
```

---

### Continuar a conversa

```text
Pode dar outro exemplo?
```

---

### Concluir um tópico

```text
Concluir tópico
```

---

### Responder uma avaliação

```text
Uma função é um bloco reutilizável de código...
```

---

### Consultar progresso

```text
Quero ver meu progresso
```

---

### Consultar avaliações

```text
Quero ver minhas avaliações
```

---
