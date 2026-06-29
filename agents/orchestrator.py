from dotenv import load_dotenv
load_dotenv()

from langchain_openai import ChatOpenAI
from langchain.agents import create_agent

# =====================================================
# MODELO
# =====================================================

llm = ChatOpenAI(
    model="gpt-5.4-mini",
    temperature=0
)

# =====================================================
# PALAVRAS-CHAVE
# =====================================================

# =====================================================
# ADMINISTRATIVO
# =====================================================

ADMINISTRATIVO = [

    # Aluno
    "aluno",
    "alunos",
    "cadastro",
    "cadastrar",
    "cadastrar aluno",
    "novo aluno",
    "criar aluno",

    # Matrícula
    "matrícula",
    "matricula",
    "matricular",
    "matricular aluno",
    "remover matrícula",
    "remover matricula",
    "cancelar matrícula",
    "cancelar matricula",
    "desmatricular",

    # Matérias
    "matérias",
    "materias",
    "disciplinas",
    "listar matérias",
    "listar materias",
    "matérias disponíveis",
    "materias disponiveis",
    "minhas matérias",
    "minhas materias",

    # Progresso
    "progresso",
    "meu progresso",
    "progresso geral",
    "percentual",
    "porcentagem",
    "desempenho",
    "evolução",
    "evolucao",

    # Avaliações
    "avaliação",
    "avaliações",
    "avaliacao",
    "avaliacoes",
    "nota",
    "notas",
    "resultado",
    "resultados",
    "feedback",
    "histórico",
    "historico",
    "histórico de avaliações",
    "historico de avaliacoes",
    "minhas avaliações",
    "minhas avaliacoes",
    "ver avaliações",
    "ver notas",
    "consultar notas",
    "consultar avaliações",
]


# =====================================================
# PYTHON
# =====================================================

PYTHON = [

    "python",

    "variável",
    "variáveis",
    "variavel",
    "variaveis",

    "tipo",
    "tipos",
    "tipo de dado",
    "tipos de dados",

    "função",
    "funções",
    "funcao",
    "funcoes",

    "classe",
    "classes",

    "objeto",
    "objetos",

    "método",
    "metodo",
    "métodos",
    "metodos",

    "atributo",
    "atributos",

    "lista",
    "listas",

    "tupla",
    "tuplas",

    "dicionário",
    "dicionários",
    "dicionario",
    "dicionarios",

    "set",
    "dict",

    "if",
    "elif",
    "else",

    "for",
    "while",

    "range",

    "lambda",

    "decorator",
    "decorators",

    "import",

    "módulo",
    "modulo",

    "pacote",

    "pip",

    "venv",

    "poo",

    "orientação a objetos",
    "orientacao a objetos",

    "herança",
    "heranca",

    "polimorfismo",

    "encapsulamento",

    "abstração",
    "abstracao",

    "exceção",
    "excecao",

    "try",
    "except",

    "arquivo",
    "arquivos",

    "json",

    "api"
]

# =====================================================
# BANCO DE DADOS
# =====================================================

BANCO = [

    "sql",

    "postgres",
    "postgresql",

    "mysql",

    "sqlite",

    "oracle",

    "banco",

    "banco de dados",

    "ddl",
    "dml",
    "dcl",

    "select",
    "insert",
    "update",
    "delete",

    "create",
    "alter",
    "drop",

    "truncate",

    "join",

    "inner join",

    "left join",

    "right join",

    "full join",

    "where",

    "group by",

    "order by",

    "having",

    "view",

    "trigger",

    "procedure",

    "function",

    "índice",
    "indice",

    "constraint",

    "primary key",

    "foreign key",

    "chave primária",
    "chave primaria",

    "chave estrangeira",

    "relacionamento",

    "modelo relacional",

    "entidade",

    "atributo",

    "normalização",
    "normalizacao",

    "modelagem",

    "tabela",

    "tabelas"
]

# =====================================================
# ALGORITMOS
# =====================================================

ALGORITMOS = [

    "algoritmo",
    "algoritmos",

    "lógica",
    "logica",

    "pseudocódigo",
    "pseudocodigo",

    "fluxograma",

    "if",
    "else",

    "for",
    "while",

    "recursão",
    "recursao",

    "vetor",
    "vetores",

    "matriz",
    "matrizes",

    "lista encadeada",

    "pilha",

    "fila",

    "árvore",
    "arvore",

    "grafo",
    "grafos",

    "ordenação",
    "ordenacao",

    "bubble sort",

    "selection sort",

    "insertion sort",

    "merge sort",

    "quick sort",

    "busca",

    "busca binária",
    "busca binaria",

    "complexidade",

    "big o"
]

# =====================================================
# ENGENHARIA
# =====================================================

ENGENHARIA = [

    "engenharia",

    "engenharia de software",

    "uml",

    "caso de uso",
    "casos de uso",

    "requisito",
    "requisitos",

    "requisito funcional",

    "requisito não funcional",
    "requisito nao funcional",

    "diagrama",
    "diagramas",

    "diagrama de classes",

    "diagrama de sequência",
    "diagrama de sequencia",

    "classe",

    "objeto",

    "ator",

    "scrum",

    "kanban",

    "sprint",

    "backlog",

    "história de usuário",
    "historia de usuario",

    "arquitetura",

    "mvc",

    "teste",

    "testes",

    "teste de software",

    "teste unitário",
    "teste unitario",

    "teste de integração",
    "teste de integracao",

    "teste funcional",

    "qualidade",

    "documentação",
    "documentacao"
]

# =====================================================
# RESPOSTAS DE AVALIAÇÃO
# =====================================================

AVALIACAO = [

    "minha resposta",
    "resposta:",
    "eu respondi",
    "minha solução",
    "minha solucao",
    "minha resposta é",
    "minha resposta e",
    "acredito que",
    "eu acho que",
    "porque",
    "pois",
    "é quando",
    "e quando",
    "significa",
    "consiste em",
    "a resposta é",
    "a resposta e"
]

# =====================================================
# MAPA DAS MATÉRIAS
# =====================================================

MATERIAS = {
    "python": 2,
    "banco": 4,
    "algoritmos": 3,
    "engenharia": 1,
}

# =====================================================
# IDENTIFICAR AGENTE
# =====================================================

def decidir_agente(mensagem: str) -> str:

    texto = mensagem.lower()

    # -------------------------------------------------
    # Conclusão de tópico
    # -------------------------------------------------

    if any(p in texto for p in [
        "concluir tópico",
        "concluir topico",
        "terminei",
        "finalizei",
        "completei",
        "próximo tópico",
        "proximo topico",
        "continuar"
    ]):
        return "current"

    # -------------------------------------------------
    # Resposta de avaliação
    # -------------------------------------------------

    if any(p in texto for p in AVALIACAO):
        return "avaliador"

    # -------------------------------------------------
    # Contagem de palavras encontradas
    # -------------------------------------------------

    pontuacao = {
        "secretario": 0,
        "python": 0,
        "banco": 0,
        "algoritmos": 0,
        "engenharia": 0
    }

    for palavra in ADMINISTRATIVO:
        if palavra in texto:
            pontuacao["secretario"] += 1

    for palavra in PYTHON:
        if palavra in texto:
            pontuacao["python"] += 1

    for palavra in BANCO:
        if palavra in texto:
            pontuacao["banco"] += 1

    for palavra in ALGORITMOS:
        if palavra in texto:
            pontuacao["algoritmos"] += 1

    for palavra in ENGENHARIA:
        if palavra in texto:
            pontuacao["engenharia"] += 1

    # -------------------------------------------------
    # Escolhe o agente com maior pontuação
    # -------------------------------------------------

    agente = max(pontuacao, key=pontuacao.get)

    # Nenhuma palavra encontrada
    if pontuacao[agente] == 0:
        return "desconhecido"

    return agente


# =====================================================
# ID DA MATÉRIA
# =====================================================

def obter_materia_id(nome_agente: str):
    """
    Retorna o ID da matéria correspondente ao agente.
    """

    return MATERIAS.get(nome_agente)


# =====================================================
# É MATÉRIA?
# =====================================================

def eh_agente_pedagogico(nome_agente: str) -> bool:
    """
    Retorna True se o agente representa uma matéria.
    """

    return nome_agente in [
        "python",
        "banco",
        "algoritmos",
        "engenharia"
    ]