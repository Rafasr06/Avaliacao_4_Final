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


# ==========================================================
# MODELO
# ==========================================================

llm = ChatOpenAI(
    model="gpt-5.4-mini",
    temperature=0.3
)


# ==========================================================
# PALAVRAS DE CONCLUSÃO
# ==========================================================

PALAVRAS_CONCLUSAO = [

    "concluir tópico",
    "concluir topico",
    "finalizei",
    "terminei",
    "já terminei",
    "ja terminei",
    "completei",
    "encerrar tópico",
    "encerrar topico",
    "pode concluir"

]


# ==========================================================
# IDENTIFICA SE O ALUNO QUER CONCLUIR
# ==========================================================

def aluno_deseja_concluir(mensagem: str) -> bool:

    texto = mensagem.lower()

    return any(
        palavra in texto
        for palavra in PALAVRAS_CONCLUSAO
    )


# ==========================================================
# PROCURA O TÓPICO PELO NOME
# ==========================================================

def localizar_topico(
    mensagem: str,
    topicos: list
):

    texto = mensagem.lower()

    for topico in topicos:

        topico_id = topico[0]
        titulo = topico[1]

        if titulo.lower() in texto:

            return (

                topico_id,

                titulo,

                topico

            )

    return None


# ==========================================================
# BUSCA O PRIMEIRO TÓPICO (fallback)
# ==========================================================

def obter_primeiro_topico(topicos: list):

    if not topicos:

        return None

    primeiro = topicos[0]

    return (

        primeiro[0],

        primeiro[1],

        primeiro

    )


# ==========================================================
# FÁBRICA DO AGENTE ESPECIALISTA
# ==========================================================

def criar_agente_especialista(

    materia_id: int,

    nome_materia: str,

    prompt_especialista: str

):


    def executar(

        student_id: int,

        mensagem: str

    ):


        # =====================================================
        # CONTEXTO
        # =====================================================

        contexto_materia = buscar_contexto_materia.invoke(
            {
                "aluno_id": student_id,
                "materia_id": materia_id
            }
        )


        progresso = buscar_progresso.invoke(
            {
                "aluno_id": student_id
            }
        )


        topicos = buscar_topicos.invoke(
            {
                "materia_id": materia_id
            }
        )


        avaliacoes = buscar_avaliacoes_aluno.invoke(
            {
                "aluno_id": student_id,
                "materia_id": materia_id
            }
        )


        memoria = memory_manager.buscar_memoria_materia(
            student_id,
            materia_id
        )


        # =====================================================
        # CONCLUSÃO DE TÓPICO
        # =====================================================

        if aluno_deseja_concluir(mensagem):


            topico = localizar_topico(
                mensagem,
                topicos
            )


            # Caso o aluno apenas diga:
            # "Concluir tópico"
            # utiliza o primeiro tópico disponível

            if topico is None:

                topico = obter_primeiro_topico(
                    topicos
                )


            if topico is None:

                return (
                    "Não encontrei tópicos cadastrados "
                    "para esta matéria."
                )


            topico_id = topico[0]

            titulo = topico[1]


            resultado = finalizar_topico.invoke(
                {
                    "aluno_id": student_id,
                    "materia_id": materia_id,
                    "topico_id": topico_id,
                    "titulo_topico": titulo
                }
            )


            texto = (

                f"✅ {resultado['mensagem']}\n\n"

                f"=============================\n"

                f"AVALIAÇÃO\n"

                f"=============================\n\n"

                f"{resultado['pergunta']}\n\n"

                "Responda esta pergunta na próxima mensagem."

            )


            salvar_mensagem.invoke(

                {
                    "aluno_id": student_id,
                    "materia_id": materia_id,
                    "role": "assistant",
                    "conteudo": texto
                }

            )


            memory_manager.adicionar_mensagem_materia(

                student_id,

                materia_id,

                texto

            )


            return texto


        # =====================================================
        # CONTEXTO PARA O LLM
        # =====================================================

        contexto = f"""
Você é especialista em {nome_materia}.

=========================
CONTEXTO DA MATÉRIA
=========================

{contexto_materia}

=========================
MEMÓRIA
=========================

{memoria}

=========================
PROGRESSO
=========================

{progresso}

=========================
TÓPICOS
=========================

{topicos}

=========================
AVALIAÇÕES
=========================

{avaliacoes}

Regras:

- Ensine apenas {nome_materia}.
- Nunca responda outra matéria.
- Utilize somente as informações fornecidas.
- Seja didático.
- Incentive o aluno a concluir os tópicos.
"""
        
        # =====================================================
        # CRIA O AGENTE ESPECIALISTA
        # =====================================================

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

                + "\n\n"

                + contexto

            )

        )


        # =====================================================
        # EXECUTA O AGENTE
        # =====================================================

        resposta = specialist_agent.invoke(

            {

                "messages": [

                    {

                        "role": "user",

                        "content": mensagem

                    }

                ]

            }

        )


        # =====================================================
        # EXTRAI O TEXTO
        # =====================================================

        try:

            texto_resposta = resposta["messages"][-1].content

        except Exception:

            texto_resposta = str(resposta)


        if texto_resposta is None:

            texto_resposta = (
                "Não consegui gerar uma resposta."
            )


        # =====================================================
        # SALVA MEMÓRIA DA MATÉRIA
        # =====================================================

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


        # =====================================================
        # PERSISTE A RESPOSTA
        # =====================================================

        salvar_mensagem.invoke(

            {

                "aluno_id": student_id,

                "materia_id": materia_id,

                "role": "assistant",

                "conteudo": texto_resposta

            }

        )


        # =====================================================
        # RETORNA AO WORKFLOW
        # =====================================================

        return texto_resposta


    # =========================================================
    # RETORNA A FUNÇÃO DO ESPECIALISTA
    # =========================================================

    return executar