from langchain_openai import ChatOpenAI
from langchain.agents import create_agent

import re


from tools.aluno_tools import (
    buscar_aluno,
    criar_aluno
)

from tools.matricula_tools import (
    matricular_aluno,
    remover_matricula,
    listar_materias_aluno
)

from tools.topico_tools import (
    buscar_progresso
)

from tools.avaliacao_tools import (
    buscar_avaliacoes_aluno
)


# ==========================================================
# MODELO
# ==========================================================

llm = ChatOpenAI(
    model="gpt-5.4-mini",
    temperature=0
)


# ==========================================================
# MAPA DE MATÉRIAS
# ==========================================================

MAPA_MATERIAS = {

    "banco": 1,
    "banco de dados": 1,

    "python": 2,

    "algoritmos": 3,

    "engenharia": 4,
    "engenharia de software": 4

}


# ==========================================================
# TOOLS DO SECRETÁRIO
# ==========================================================

secretary_tools = [

    buscar_aluno,

    criar_aluno,

    matricular_aluno,

    remover_matricula,

    listar_materias_aluno,

    buscar_progresso,

    buscar_avaliacoes_aluno

]


# ==========================================================
# PROMPT
# ==========================================================

secretary_prompt = """

Você é o Agente Secretário.

Você executa apenas tarefas administrativas.

Você NÃO ensina conteúdos.

Você NÃO responde dúvidas de matérias.

Você NÃO corrige exercícios.

Sua função:

- cadastro de alunos
- matrícula
- remoção de matrícula
- consulta de progresso
- consulta de avaliações


Sempre utilize as ferramentas disponíveis.

Nunca invente dados.

"""


# ==========================================================
# AGENTE BASE
# ==========================================================

secretary_agent = create_agent(
    model=llm,
    tools=secretary_tools,
    system_prompt=secretary_prompt
)



# ==========================================================
# IDENTIFICAR MATÉRIA
# ==========================================================

def identificar_materia(texto):

    texto = texto.lower()

    for nome, codigo in MAPA_MATERIAS.items():

        if nome in texto:

            return codigo


    return None



# ==========================================================
# EXECUTOR SECRETÁRIO
# ==========================================================

def executar_secretario(
    aluno_id: int,
    mensagem: str
):

    texto = mensagem.lower()



    # ======================================================
    # CADASTRO
    # ======================================================

    if (
        "cadastrar" in texto
        or "cadastro" in texto
        or "novo aluno" in texto
    ):


        nome = None


        padrao = re.search(
            r"(?:aluno|nome)\s*[:\-]?\s*(.+)",
            mensagem,
            re.IGNORECASE
        )


        if padrao:

            nome = padrao.group(1).strip()



        if not nome:

            return (
                "Informe o nome completo do aluno "
                "para realizar o cadastro."
            )



        resultado = criar_aluno.invoke(
            {
                "nome": nome
            }
        )


        return (
            "Aluno cadastrado com sucesso.\n\n"
            f"ID: {resultado['student_id']}\n"
            f"Matrícula: {resultado['matricula']}"
        )




    # ======================================================
    # MATRÍCULA
    # ======================================================

    if (
        "matricular" in texto
        or "matrícula" in texto
        or "matricula" in texto
    ):


        materia_id = identificar_materia(
            texto
        )


        if not materia_id:

            return (
                "Informe qual matéria deseja cursar."
            )



        resultado = matricular_aluno.invoke(
            {
                "aluno_id": aluno_id,
                "materia_id": materia_id
            }
        )


        return resultado




    # ======================================================
    # REMOVER MATRÍCULA
    # ======================================================

    if (
        "remover matrícula" in texto
        or "cancelar matrícula" in texto
        or "remover matricula" in texto
    ):


        materia_id = identificar_materia(
            texto
        )


        if not materia_id:

            return (
                "Informe qual matéria deseja remover."
            )


        resultado = remover_matricula.invoke(
            {
                "aluno_id": aluno_id,
                "materia_id": materia_id
            }
        )


        return resultado



    # ======================================================
    # LISTAR MATÉRIAS
    # ======================================================

    if (
        "minhas matérias" in texto
        or "materias matriculadas" in texto
        or "matérias matriculadas" in texto
    ):


        resultado = listar_materias_aluno.invoke(
            {
                "aluno_id": aluno_id
            }
        )


        return str(resultado)



    # ======================================================
    # PROGRESSO
    # ======================================================

    if "progresso" in texto:


        resultado = buscar_progresso.invoke(
            {
                "aluno_id": aluno_id
            }
        )


        return str(resultado)



    # ======================================================
    # AVALIAÇÕES
    # ======================================================

    if (
        "avaliação" in texto
        or "avaliacao" in texto
        or "nota" in texto
    ):


        resultado = buscar_avaliacoes_aluno.invoke(
            {
                "aluno_id": aluno_id,
                "materia_id": 1
            }
        )


        return str(resultado)



    # ======================================================
    # FALLBACK LLM
    # ======================================================

    resposta = secretary_agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": mensagem
                }
            ]
        }
    )


    return resposta["messages"][-1].content