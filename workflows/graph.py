from typing import TypedDict, Optional, List

from langgraph.graph import StateGraph, END


from agents.orchestrator import decidir_agente

from agents.secretary_agent import executar_secretario
from agents.python_agent import executar_python_agent
from agents.banco_agent import executar_banco_agent
from agents.algoritmos_agent import executar_algoritmos_agent
from agents.engenharia_agent import executar_engenharia_agent
from agents.avaliador_agent import executar_avaliador

from memory.memory_manager import memory_manager


from tools.conversa_tools import salvar_mensagem
from tools.matricula_tools import verificar_matricula
from tools.topico_tools import contar_topicos_concluidos
from tools.avaliacao_tools import (
    buscar_avaliacao_pendente,
    buscar_avaliacao_por_id
)



# =====================================================
# ESTADO
# =====================================================

class WorkflowState(TypedDict):

    student_id: int

    message: str

    response: str

    materia_id: Optional[int]

    current_subject: Optional[str]

    current_topic: Optional[str]

    completed_topics: List

    conversation_history: List

    next_agent: str

    last_agent: Optional[str]

    avaliacao_id: Optional[int]

    avaliacao_pergunta: Optional[str]

    avaliacao_resposta: Optional[str]



# =====================================================
# MAPA DAS MATÉRIAS
# =====================================================

MATERIAS = {

    "banco": 1,

    "python": 2,

    "algoritmos": 3,

    "engenharia": 4

}



# =====================================================
# ENTRADA
# =====================================================

def entrada(state: WorkflowState):


    state.setdefault(
        "conversation_history",
        []
    )


    state.setdefault(
        "completed_topics",
        []
    )


    state.setdefault(
        "current_subject",
        None
    )


    state.setdefault(
        "current_topic",
        None
    )


    state.setdefault(
        "materia_id",
        None
    )


    aluno = state["student_id"]


    # Memória global do aluno

    memory_manager.adicionar_mensagem_global(

        aluno,

        state["message"]

    )


    state["conversation_history"].append(

        {

            "role":"user",

            "content":state["message"]

        }

    )


    return state
    
def verificar_avaliacao_pendente(state: WorkflowState):

    avaliacao = buscar_avaliacao_pendente.invoke(
        {
            "aluno_id": state["student_id"]
        }
    )

    if avaliacao:

        dados = avaliacao[0]

        state["avaliacao_id"] = dados[0]
        state["avaliacao_pergunta"] = dados[4]
        state["avaliacao_resposta"] = state["message"]

        state["next_agent"] = "avaliador"

    else:

        # LIMPA TODO O ESTADO DA AVALIAÇÃO
        state["avaliacao_id"] = None
        state["avaliacao_pergunta"] = None
        state["avaliacao_resposta"] = None

        state["next_agent"] = "orquestrador"


    return state
# =====================================================
# SALVAR MENSAGEM USUÁRIO
# =====================================================

def salvar_usuario(state):


    salvar_mensagem.invoke(

        {

            "aluno_id":
                state["student_id"],


            "materia_id":
                state.get("materia_id"),


            "role":
                "user",


            "conteudo":
                state["message"]

        }

    )


    return state




# =====================================================
# ORQUESTRADOR
# =====================================================

def orquestrador(state):

    agente = decidir_agente(state["message"])

    print("\n========== ORQUESTRADOR ==========")
    print("Mensagem:", state["message"])
    print("Current Subject:", state.get("current_subject"))
    print("Agente decidido:", agente)

    # Continua na matéria atual
    if agente == "current":
        agente = state.get("current_subject") or "secretario"

    # Mantém a conversa na matéria atual
    if agente == "desconhecido":
        agente = state.get("current_subject") or "secretario"

    print("Agente final:", agente)
    print("==================================\n")

    state["next_agent"] = agente
    state["last_agent"] = "orchestrator"

    return state




# =====================================================
# VALIDAR MATRÍCULA
# =====================================================

def validar_matricula(state):


    agente = state["next_agent"]


    if agente == "secretario":

        return state



    materia_id = MATERIAS.get(
        agente
    )


    if materia_id is None:

        return state



    matriculado = verificar_matricula.invoke(

        {

            "aluno_id":
                state["student_id"],


            "materia_id":
                materia_id

        }

    )



    if not matriculado:


        state["response"] = (

            "Você não possui matrícula nesta matéria. "
            "Solicite a matrícula ao agente secretário."
        )


        state["next_agent"] = "persistencia"


        return state



    state["materia_id"] = materia_id


    return state





# =====================================================
# BLOQUEIO DE TROCA DE MATÉRIA
# =====================================================

def validar_troca_materia(state):


    atual = state.get(
        "current_subject"
    )


    proxima = state["next_agent"]



    if atual is None:

        return state



    if proxima == "secretario":

        return state



    if proxima == atual:

        return state



    materia_id = MATERIAS[atual]



    concluidos = contar_topicos_concluidos.invoke(

        {

            "aluno_id":
                state["student_id"],


            "materia_id":
                materia_id

        }

    )



    if concluidos == 0:


        state["response"] = (

            "Troca de matéria bloqueada. "
            "Você precisa concluir pelo menos "
            "um tópico da matéria atual antes "
            "de acessar outra disciplina."
        )


        state["next_agent"] = "persistencia"



    return state




# =====================================================
# AGENTES
# =====================================================

def secretario_node(state):


    resposta = executar_secretario(

        state["student_id"],

        state["message"]

    )


    state["response"] = resposta


    state["materia_id"] = None


    state["last_agent"] = "secretario"


    return state





def python_node(state):


    resposta = executar_python_agent(

        state["student_id"],

        state["message"]

    )


    state["response"] = resposta


    state["current_subject"] = "python"


    state["materia_id"] = 2


    state["last_agent"] = "python"


    return state





def banco_node(state):


    resposta = executar_banco_agent(

        state["student_id"],

        state["message"]

    )


    state["response"] = resposta


    state["current_subject"] = "banco"


    state["materia_id"] = 1


    state["last_agent"] = "banco"


    return state





def algoritmos_node(state):


    resposta = executar_algoritmos_agent(

        state["student_id"],

        state["message"]

    )


    state["response"] = resposta


    state["current_subject"] = "algoritmos"


    state["materia_id"] = 3


    state["last_agent"] = "algoritmos"


    return state





def engenharia_node(state):


    resposta = executar_engenharia_agent(

        state["student_id"],

        state["message"]

    )


    state["response"] = resposta


    state["current_subject"] = "engenharia"


    state["materia_id"] = 4


    state["last_agent"] = "engenharia"


    return state

def avaliador_node(state: WorkflowState):

    resposta = executar_avaliador(

        state["avaliacao_id"],

        state["avaliacao_pergunta"],

        state["avaliacao_resposta"]

    )

    state["response"] = resposta

    state["last_agent"] = "avaliador"

    return state




# =====================================================
# PERSISTÊNCIA
# =====================================================

def persistencia(state: WorkflowState):


    materia_id = state.get("materia_id")


    # Recupera a matéria pelo contexto atual caso não exista ID
    if materia_id is None:

        mapa_materias = {

            "banco": 1,

            "python": 2,

            "algoritmos": 3,

            "engenharia": 4

        }


        materia_id = mapa_materias.get(
            state.get("current_subject"),
            1
        )



    salvar_mensagem.invoke(

        {

            "aluno_id":
                state["student_id"],


            "materia_id":
                materia_id,


            "role":
                "assistant",


            "conteudo":
                state["response"]

        }

    )



    memory_manager.adicionar_mensagem_global(

        state["student_id"],

        state["response"]

    )



    state["conversation_history"].append(

        {

            "role":"assistant",

            "content":
                state["response"]

        }

    )


    return state




# =====================================================
# FINAL
# =====================================================

def finalizacao(state):

    return state




# =====================================================
# ROTEAMENTO
# =====================================================

def escolher_proximo_avaliacao(state: WorkflowState):

    if state.get("next_agent") == "avaliador":
        return "avaliador"

    return "orquestrador"

def escolher_proximo_no(state: WorkflowState):

    return state["next_agent"]



# =====================================================
# GRAFO
# =====================================================

workflow = StateGraph(
    WorkflowState
)



workflow.add_node(
    "entrada",
    entrada
)

workflow.add_node(
    "verificar_avaliacao",
    verificar_avaliacao_pendente
)


workflow.add_node(
    "orquestrador",
    orquestrador
)


workflow.add_node(
    "validar_matricula",
    validar_matricula
)


workflow.add_node(
    "validar_troca",
    validar_troca_materia
)


workflow.add_node(
    "secretario",
    secretario_node
)


workflow.add_node(
    "python",
    python_node
)


workflow.add_node(
    "banco",
    banco_node
)


workflow.add_node(
    "algoritmos",
    algoritmos_node
)


workflow.add_node(
    "engenharia",
    engenharia_node
)

workflow.add_node(
    "avaliador",
    avaliador_node
)

workflow.add_node(
    "persistencia",
    persistencia
)


workflow.add_node(
    "finalizacao",
    finalizacao
)



workflow.set_entry_point(
    "entrada"
)



workflow.add_edge(
    "entrada",
    "verificar_avaliacao"
)

workflow.add_conditional_edges(
    "verificar_avaliacao",
    escolher_proximo_avaliacao,
    {
        "avaliador": "avaliador",
        "orquestrador": "orquestrador"
    }
)



workflow.add_edge(
    "orquestrador",
    "validar_matricula"
)



workflow.add_edge(
    "validar_matricula",
    "validar_troca"
)



workflow.add_conditional_edges(

    "validar_troca",

    escolher_proximo_no,

    {

        "secretario":"secretario",

        "python":"python",

        "banco":"banco",

        "algoritmos":"algoritmos",

        "engenharia":"engenharia",

        "persistencia":"persistencia"

    }

)



workflow.add_edge(
    "secretario",
    "persistencia"
)


workflow.add_edge(
    "python",
    "persistencia"
)

workflow.add_edge(
    "avaliador",
    "persistencia"
)


workflow.add_edge(
    "banco",
    "persistencia"
)


workflow.add_edge(
    "algoritmos",
    "persistencia"
)


workflow.add_edge(
    "engenharia",
    "persistencia"
)


workflow.add_edge(
    "persistencia",
    "finalizacao"
)


workflow.add_edge(
    "finalizacao",
    END
)



app = workflow.compile()
