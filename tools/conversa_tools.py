from langchain_core.tools import tool
from database.connection import get_connection


# ==========================================================
# SALVAR MENSAGEM
# ==========================================================

@tool
def salvar_mensagem(
    aluno_id: int,
    materia_id: int,
    role: str,
    conteudo: str
):
    """
    Salva uma mensagem no histórico.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO historico_conversa
        (
            aluno_id,
            materia_id,
            role,
            conteudo
        )

        VALUES
        (
            %s,
            %s,
            %s,
            %s
        )
        """,
        (
            aluno_id,
            materia_id,
            role,
            conteudo
        )
    )

    conn.commit()

    cursor.close()
    conn.close()

    return True


# ==========================================================
# CONTEXTO DA MATÉRIA
# ==========================================================

@tool
def buscar_contexto_materia(
    aluno_id: int,
    materia_id: int,
    limite: int = 10
):
    """
    Retorna as últimas mensagens da matéria.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT

            role,

            conteudo

        FROM historico_conversa

        WHERE

            aluno_id = %s

            AND

            materia_id = %s

        ORDER BY criado_em DESC

        LIMIT %s
        """,
        (
            aluno_id,
            materia_id,
            limite
        )
    )

    dados = cursor.fetchall()

    cursor.close()
    conn.close()

    return list(reversed(dados))


# ==========================================================
# MEMÓRIA GLOBAL
# ==========================================================

@tool
def buscar_memoria_global(
    aluno_id: int,
    limite: int = 20
):
    """
    Retorna as últimas mensagens do aluno,
    independentemente da matéria.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT

            role,

            conteudo,

            materia_id

        FROM historico_conversa

        WHERE

            aluno_id = %s

        ORDER BY criado_em DESC

        LIMIT %s
        """,
        (
            aluno_id,
            limite
        )
    )

    dados = cursor.fetchall()

    cursor.close()
    conn.close()

    return list(reversed(dados))