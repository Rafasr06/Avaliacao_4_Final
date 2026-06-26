from langchain_openai import ChatOpenAI
from langchain.agents import create_agent

from memory.memory_manager import memory_manager

from tools.topico_tools import (
    buscar_topicos,
    buscar_progresso
)

from tools.conversa_tools import (
    buscar_contexto_materia,
    salvar_mensagem
)

from tools.avaliacao_tools import (
    buscar_avaliacoes_aluno
)

from tools.finalizar_topico import (
    finalizar_topico
)


# ============================================================
# MODELO
# ============================================================

llm = ChatOpenAI(
    model="gpt-5.4-mini",
    temperature=0.3
)


# ============================================================
# PALAVRAS QUE INDICAM CONCLUSÃO DE TÓPICO
# ============================================================

PALAVRAS_CONCLUSAO = [

    "concluir tópico",

    "concluir topico",

    "finalizei",

    "terminei",

    "já terminei",

    "ja terminei",

    "completei",

    "pode concluir",

    "encerrar tópico",

    "encerrar topico"

]


# ============================================================
# PROCURA TÓPICO PELO TÍTULO
# ============================================================

def localizar_topico(
    mensagem: str,
    topicos: list
):

    mensagem = mensagem.lower()

    for topico in topicos:

        topico_id = topico[0]

        titulo = topico[1]

        if titulo.lower() in mensagem:

            return (

                topico_id,

                titulo

            )

    return None


# ============================================================
# DETECTA CONCLUSÃO
# ============================================================

def aluno_deseja_concluir(
    mensagem: str
):

    texto = mensagem.lower()

    return any(

        palavra in texto

        for palavra in PALAVRAS_CONCLUSAO

    )


# ============================================================
# FÁBRICA DOS AGENTES ESPECIALISTAS
# ============================================================

def criar_agente_especialista(

    materia_id: int,

    nome_materia: str,

    prompt_especialista: str

):
    # ========================================================
    # FUNÇÃO INTERNA DE EXECUÇÃO DO ESPECIALISTA
    # ========================================================

    def executar(

        student_id: int,

        mensagem: str

    ):


        # ----------------------------------------------------
        # 1 - Buscar contexto isolado da matéria
        # ----------------------------------------------------

        contexto_materia = buscar_contexto_materia.invoke(
            {
                "aluno_id": student_id,
                "materia_id": materia_id
            }
        )


        # ----------------------------------------------------
        # 2 - Buscar progresso do aluno
        # ----------------------------------------------------

        progresso = buscar_progresso.invoke(
            {
                "aluno_id": student_id
            }
        )


        # ----------------------------------------------------
        # 3 - Buscar tópicos disponíveis da matéria
        # ----------------------------------------------------

        topicos = buscar_topicos.invoke(
            {
                "materia_id": materia_id
            }
        )


        # ----------------------------------------------------
        # 4 - Buscar avaliações anteriores
        # ----------------------------------------------------

        avaliacoes = buscar_avaliacoes_aluno.invoke(
            {
                "aluno_id": student_id,

                "materia_id": materia_id
            }
        )


        # ----------------------------------------------------
        # 5 - Memória isolada em memória RAM
        # ----------------------------------------------------

        memoria = memory_manager.buscar_memoria_materia(

            student_id,

            materia_id

        )


        # ----------------------------------------------------
        # 6 - Verificar se aluno quer concluir tópico
        # ----------------------------------------------------

        if aluno_deseja_concluir(mensagem):


            topico = localizar_topico(

                mensagem,

                topicos

            )


            if topico:


                topico_id, titulo = topico


                resultado = finalizar_topico(

                    aluno_id=student_id,

                    materia_id=materia_id,

                    topico_id=topico_id,

                    titulo_topico=titulo

                )


                salvar_mensagem.invoke(

                    {

                        "aluno_id": student_id,

                        "materia_id": materia_id,

                        "role": "assistant",

                        "conteudo": resultado

                    }

                )


                memory_manager.adicionar_mensagem_materia(

                    student_id,

                    materia_id,

                    resultado

                )


                return resultado



            else:


                return (

                    "Não consegui identificar qual tópico "

                    "deve ser concluído. "

                    "Informe o nome exato do tópico."

                )


        # ----------------------------------------------------
        # 7 - Montagem do contexto permitido
        # ----------------------------------------------------

        contexto = f"""

Você é o agente especialista da matéria:

{nome_materia}


Sua função é ensinar somente esta matéria.


=========================
CONTEXTO DA MATÉRIA
=========================

{contexto_materia}


=========================
MEMÓRIA RECENTE
=========================

{memoria}


=========================
PROGRESSO DO ALUNO
=========================

{progresso}


=========================
TÓPICOS DISPONÍVEIS
=========================

{topicos}


=========================
AVALIAÇÕES REALIZADAS
=========================

{avaliacoes}


REGRAS:

- Não responda assuntos de outras matérias.
- Não utilize memória de outras matérias.
- Não invente informações do banco.
- Utilize apenas o contexto fornecido.
- Seja didático.
- Oriente o aluno a concluir tópicos.
"""
        # ----------------------------------------------------
        # 8 - Criar agente LangChain
        # ----------------------------------------------------

        specialist_agent = create_agent(

            model=llm,

            tools=[

                buscar_topicos,

                buscar_progresso,

                buscar_contexto_materia,

                buscar_avaliacoes_aluno

            ],

            system_prompt=(

                prompt_especialista

                +

                "\n\n"

                +

                contexto

            )

        )


        # ----------------------------------------------------
        # 9 - Executar agente
        # ----------------------------------------------------

        resposta = specialist_agent.invoke(

            {

                "messages":[

                    {

                        "role":"user",

                        "content":mensagem

                    }

                ]

            }

        )


        texto_resposta = (

            resposta["messages"][-1]

            .content

        )


        # ----------------------------------------------------
        # 10 - Salvar memória da matéria
        # ----------------------------------------------------

        memory_manager.adicionar_mensagem_materia(

            student_id,

            materia_id,

            mensagem

        )


        memory_manager.adicionar_mensagem_materia(

            student_id,

            materia_id,

            texto_resposta

        )


        # ----------------------------------------------------
        # 11 - Persistir resposta
        # ----------------------------------------------------

        salvar_mensagem.invoke(

            {

                "aluno_id": student_id,

                "materia_id": materia_id,

                "role": "assistant",

                "conteudo": texto_resposta

            }

        )


        return texto_resposta



    # ========================================================
    # Retorna função executável
    # ========================================================

    return executar