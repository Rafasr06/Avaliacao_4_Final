from tools.topico_tools import (
    concluir_topico,
    verificar_topico_concluido
)

from tools.avaliacao_tools import (
    criar_avaliacao,
    atualizar_nota,
    atualizar_feedback
)


def finalizar_topico(
    aluno_id,
    materia_id,
    topico_id,
    titulo_topico
):
    """
    Finaliza um tópico,
    cria avaliação,
    corrige automaticamente
    e gera feedback.
    """

    ja_concluido = verificar_topico_concluido.invoke(
        {
            "aluno_id": aluno_id,
            "topico_id": topico_id
        }
    )

    if ja_concluido:

        return (
            "Este tópico já foi concluído."
        )


    concluir_topico.invoke(
        {
            "aluno_id": aluno_id,
            "topico_id": topico_id
        }
    )


    avaliacao_id = criar_avaliacao.invoke(
        {

            "aluno_id": aluno_id,

            "materia_id": materia_id,

            "topico_id": topico_id,

            "titulo": f"Avaliação - {titulo_topico}"

        }
    )


    # Futuramente a nota poderá vir do Evaluation Agent

    nota = 10


    atualizar_nota.invoke(
        {
            "avaliacao_id": avaliacao_id,
            "nota": nota
        }
    )


    atualizar_feedback.invoke(
        {

            "avaliacao_id": avaliacao_id,

            "feedback":
            (
                f"O aluno concluiu o tópico "
                f"'{titulo_topico}' "
                f"com aproveitamento excelente."
            )

        }
    )


    return (
        f"""
Tópico concluído.

 {titulo_topico}

Avaliação criada automaticamente.

Nota: {nota}

✔ Feedback registrado.
"""
    )