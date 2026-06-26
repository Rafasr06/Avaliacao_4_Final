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

ADMINISTRATIVO = [
    "cadastro",
    "cadastrar",
    "aluno",
    "matrícula",
    "matricula",
    "matricular",
    "remover matrícula",
    "cancelar matrícula",
    "progresso geral",
    "listar matérias",
    "matérias disponíveis",
    "disciplinas",
]

PYTHON = [
    "python",
    "variável",
    "variavel",
    "função",
    "funcao",
    "classe",
    "objeto",
    "lista",
    "tupla",
    "dicionário",
    "dicionario",
    "set",
    "herança",
    "heranca",
    "polimorfismo",
    "encapsulamento",
    "decorator",
    "lambda",
    "pip",
    "venv"
]

BANCO = [
    "sql",
    "postgresql",
    "postgres",
    "banco",
    "banco de dados",
    "select",
    "insert",
    "update",
    "delete",
    "join",
    "inner join",
    "left join",
    "right join",
    "normalização",
    "normalizacao",
    "modelagem",
    "tabela",
    "chave primária",
    "primary key",
    "foreign key"
]

ALGORITMOS = [
    "algoritmo",
    "algoritmos",
    "recursão",
    "recursao",
    "if",
    "else",
    "for",
    "while",
    "vetor",
    "vetores",
    "matriz",
    "lista encadeada",
    "pilha",
    "fila",
    "árvore",
    "arvore",
    "ordenação",
    "ordenacao",
    "busca binária"
]

ENGENHARIA = [
    "engenharia",
    "engenharia de software",
    "uml",
    "caso de uso",
    "casos de uso",
    "requisito",
    "requisitos",
    "teste de software",
    "teste",
    "scrum",
    "kanban",
    "arquitetura",
    "diagrama",
    "classe",
    "sequência"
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
    """
    Retorna apenas o nome do próximo agente.

    Nunca executa nenhum agente.
    Nunca consulta banco.
    Nunca altera estado.
    """

    texto = mensagem.lower()

    if any(p in texto for p in ADMINISTRATIVO):
        return "secretario"

    if any(p in texto for p in PYTHON):
        return "python"

    if any(p in texto for p in BANCO):
        return "banco"

    if any(p in texto for p in ALGORITMOS):
        return "algoritmos"

    if any(p in texto for p in ENGENHARIA):
        return "engenharia"

    return "desconhecido"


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