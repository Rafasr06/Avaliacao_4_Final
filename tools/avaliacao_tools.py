from langchain_core.tools import tool
from database.connection import get_connection



# ==========================================================
# CRIAR AVALIAÇÃO
# ==========================================================

@tool
def criar_avaliacao(
    aluno_id: int,
    materia_id: int,
    topico_id: int,
    titulo: str
):
    """
    Cria uma avaliação vinculada ao aluno,
    matéria e tópico.
    """

    conn = get_connection()
    cursor = conn.cursor()


    cursor.execute(
        """
        INSERT INTO avaliacao
        (
            aluno_id,
            materia_id,
            topico_id,
            titulo,
            status
        )

        VALUES
        (
            %s,
            %s,
            %s,
            %s,
            'pendente'
        )

        RETURNING id
        """,
        (
            aluno_id,
            materia_id,
            topico_id,
            titulo
        )
    )


    avaliacao_id = cursor.fetchone()[0]


    conn.commit()

    cursor.close()
    conn.close()


    return avaliacao_id





# ==========================================================
# ATUALIZAR NOTA
# ==========================================================

@tool
def atualizar_nota(
    avaliacao_id: int,
    nota: float
):
    """
    Atualiza a nota obtida pelo aluno
    em uma avaliação.
    """

    conn = get_connection()
    cursor = conn.cursor()


    cursor.execute(
        """
        UPDATE avaliacao

        SET nota = %s

        WHERE id = %s
        """,
        (
            nota,
            avaliacao_id
        )
    )


    conn.commit()

    cursor.close()
    conn.close()


    return "Nota atualizada"





# ==========================================================
# ATUALIZAR FEEDBACK
# ==========================================================

@tool
def atualizar_feedback(
    avaliacao_id: int,
    feedback: str
):
    """
    Atualiza o feedback da avaliação
    e marca como corrigida.
    """

    conn = get_connection()
    cursor = conn.cursor()


    cursor.execute(
        """
        UPDATE avaliacao

        SET
            feedback_ia = %s,
            status = 'corrigida'

        WHERE id = %s
        """,
        (
            feedback,
            avaliacao_id
        )
    )


    conn.commit()

    cursor.close()
    conn.close()


    return "Feedback atualizado"





# ==========================================================
# BUSCAR AVALIAÇÕES DO ALUNO
# ==========================================================

@tool
def buscar_avaliacoes_aluno(
    aluno_id: int,
    materia_id: int
):
    """
    Busca todas as avaliações realizadas
    pelo aluno em uma matéria específica.
    """

    conn = get_connection()
    cursor = conn.cursor()


    cursor.execute(
        """
        SELECT

            id,

            titulo,

            nota,

            feedback_ia,

            status,

            data_envio


        FROM avaliacao


        WHERE

            aluno_id = %s

        AND

            materia_id = %s


        ORDER BY data_envio DESC
        """,
        (
            aluno_id,
            materia_id
        )
    )


    dados = cursor.fetchall()


    cursor.close()
    conn.close()


    return dados





# ==========================================================
# BUSCAR AVALIAÇÃO POR TÓPICO
# ==========================================================

@tool
def buscar_avaliacao_topico(
    aluno_id: int,
    topico_id: int
):
    """
    Busca a avaliação de um aluno
    relacionada a um tópico específico.
    """

    conn = get_connection()
    cursor = conn.cursor()


    cursor.execute(
        """
        SELECT

            id,

            nota,

            feedback_ia,

            status


        FROM avaliacao


        WHERE

            aluno_id = %s

        AND

            topico_id = %s
        """,
        (
            aluno_id,
            topico_id
        )
    )


    resultado = cursor.fetchone()


    cursor.close()
    conn.close()


    return resultado