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
    titulo: str,
    pergunta: str
):
    """
    Cria uma avaliação pendente vinculada
    ao aluno, matéria e tópico.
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
            pergunta,
            status
        )

        VALUES
        (
            %s,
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
            titulo,
            pergunta
        )
    )

    avaliacao_id = cursor.fetchone()[0]

    conn.commit()

    cursor.close()
    conn.close()

    return avaliacao_id



# ==========================================================
# BUSCAR AVALIAÇÃO PENDENTE
# ==========================================================

@tool
def buscar_avaliacao_pendente(
    aluno_id: int
):
    """
    Retorna avaliações pendentes
    aguardando resposta do aluno.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT

            id,
            materia_id,
            topico_id,
            titulo,
            pergunta

        FROM avaliacao

        WHERE

            aluno_id = %s

            AND status = 'pendente'

        ORDER BY data_envio ASC
        """,
        (
            aluno_id,
        )
    )

    dados = cursor.fetchall()

    cursor.close()
    conn.close()

    return dados



# ==========================================================
# SALVAR RESPOSTA DO ALUNO
# ==========================================================

@tool
def salvar_resposta_avaliacao(
    avaliacao_id: int,
    resposta: str
):
    """
    Salva a resposta enviada pelo aluno
    para uma avaliação.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE avaliacao

        SET resposta_aluno = %s

        WHERE id = %s
        """,
        (
            resposta,
            avaliacao_id
        )
    )

    conn.commit()

    cursor.close()
    conn.close()

    return True



# ==========================================================
# ATUALIZAR NOTA
# ==========================================================

@tool
def atualizar_nota(
    avaliacao_id: int,
    nota: float
):
    """
    Atualiza a nota calculada pela IA.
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

    return True



# ==========================================================
# ATUALIZAR FEEDBACK
# ==========================================================

@tool
def atualizar_feedback(
    avaliacao_id: int,
    feedback: str
):
    """
    Atualiza o feedback da IA
    e finaliza a avaliação.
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

    return True



# ==========================================================
# HISTÓRICO DE AVALIAÇÕES
# ==========================================================

@tool
def buscar_avaliacoes_aluno(
    aluno_id: int,
    materia_id: int
):
    """
    Retorna todas as avaliações
    realizadas pelo aluno naquela matéria.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT

            titulo,
            pergunta,
            nota,
            feedback_ia,
            status,
            data_envio

        FROM avaliacao

        WHERE

            aluno_id = %s

            AND materia_id = %s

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
# BUSCAR AVALIAÇÃO POR ID
# ==========================================================

@tool
def buscar_avaliacao_por_id(
    avaliacao_id: int
):
    """
    Busca uma avaliação específica pelo ID.
    Retorna os dados necessários para correção pela IA.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT

            id,
            aluno_id,
            materia_id,
            topico_id,
            titulo,
            pergunta,
            resposta_aluno,
            nota,
            feedback_ia,
            status

        FROM avaliacao

        WHERE id = %s
        """,
        (
            avaliacao_id,
        )
    )

    avaliacao = cursor.fetchone()

    cursor.close()
    conn.close()

    return avaliacao
@tool
def salvar_resposta_avaliacao(
    avaliacao_id: int,
    resposta: str
):
    """
    Salva a resposta enviada pelo aluno.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE avaliacao

        SET resposta_aluno=%s

        WHERE id=%s
        """,
        (
            resposta,
            avaliacao_id
        )
    )

    conn.commit()

    cursor.close()
    conn.close()

    return True
@tool
def buscar_todas_avaliacoes_aluno(
    aluno_id: int
):
    """
    Retorna todas as avaliações realizadas pelo aluno em todas as matérias.
    """

    conn = get_connection()

    cursor = conn.cursor()


    cursor.execute(
        """
        SELECT

            a.id,

            m.nome AS materia,

            t.titulo AS topico,

            a.titulo,

            a.nota,

            a.feedback_ia,

            a.status


        FROM avaliacao a


        JOIN materia m

        ON m.id = a.materia_id


        JOIN topico t

        ON t.id = a.topico_id


        WHERE a.aluno_id=%s


        ORDER BY a.id DESC
        """,
        (
            aluno_id,
        )
    )


    dados = cursor.fetchall()


    cursor.close()
    conn.close()


    return dados