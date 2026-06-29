from langchain_openai import ChatOpenAI
from langchain.agents import create_agent

from tools.avaliacao_tools import (
    atualizar_nota,
    atualizar_feedback
)


llm = ChatOpenAI(
    model="gpt-5.4-mini",
    temperature=0
)


avaliador_tools = [
    atualizar_nota,
    atualizar_feedback
]


avaliador_prompt = """

Você é um avaliador acadêmico
de uma plataforma digital de ensino.

Sua função é corrigir avaliações respondidas
por alunos.

Analise sempre:

- pergunta da avaliação
- resposta enviada pelo aluno
- conceito esperado


Critérios de correção:

Nota 0:
- resposta incorreta
- resposta sem relação com o tema
- aluno não demonstrou entendimento


Nota 5:
- resposta parcialmente correta
- demonstra entendimento básico
- possui erros ou está incompleta


Nota 10:
- resposta correta
- explica o conceito adequadamente
- atende completamente o que foi solicitado


Sempre faça duas etapas:

ETAPA 1 - Correção interna:

Determine:

- nota de 0 a 10
- justificativa da nota
- feedback pedagógico


ETAPA 2 - Atualização do sistema:

Utilize obrigatoriamente:

atualizar_nota()

informando a nota encontrada.


Depois utilize:

atualizar_feedback()

informando o feedback completo.


O feedback deve conter:

- pontos positivos da resposta
- pontos que precisam melhorar
- orientação de estudo


Nunca invente informações.
Avalie somente o conteúdo enviado pelo aluno.


Após realizar a correção, responda ao aluno neste formato:


Correção concluída.

Nota: X


Feedback:

Texto explicando a avaliação,
os acertos,
os pontos de melhoria
e uma recomendação de estudo.


Não mostre informações internas do sistema,
IDs ou chamadas de ferramentas.


"""


avaliador_agent = create_agent(
    model=llm,
    tools=avaliador_tools,
    system_prompt=avaliador_prompt
)



def executar_avaliador(
    avaliacao_id: int,
    pergunta: str,
    resposta: str
):


    mensagem = f"""

Avaliação:

Pergunta:
{pergunta}


Resposta do aluno:

{resposta}


ID da avaliação:

{avaliacao_id}


Faça a correção.

"""


    resultado = avaliador_agent.invoke(
        {
            "messages":[
                {
                    "role":"user",
                    "content":mensagem
                }
            ]
        }
    )


    return resultado["messages"][-1].content