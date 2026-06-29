from langchain_core.tools import tool

from tools.topico_tools import concluir_topico
from tools.avaliacao_tools import criar_avaliacao


@tool
def finalizar_topico(
    aluno_id: int,
    materia_id: int,
    topico_id: int,
    titulo_topico: str
):
    """
    Finaliza um tópico concluído pelo aluno
    e cria uma avaliação pendente.
    """

    # Marca o tópico como concluído
    concluir_topico.invoke(
        {
            "aluno_id": aluno_id,
            "topico_id": topico_id
        }
    )

    # Pergunta padrão da avaliação
    pergunta_avaliacao = (
        f"Explique o conteúdo estudado no tópico '{titulo_topico}' "
        "e apresente um exemplo prático."
    )

    # Cria a avaliação
    avaliacao_id = criar_avaliacao.invoke(
        {
            "aluno_id": aluno_id,
            "materia_id": materia_id,
            "topico_id": topico_id,
            "titulo": f"Avaliação - {titulo_topico}",
            "pergunta": pergunta_avaliacao
        }
    )

    return {
        "mensagem": "Tópico concluído. Uma avaliação foi criada.",
        "avaliacao_id": avaliacao_id,
        "pergunta": pergunta_avaliacao
    }