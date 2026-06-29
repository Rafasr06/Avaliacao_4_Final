from tools.finalizar_topico import finalizar_topico


resultado = finalizar_topico.invoke(
    {
        "aluno_id": 1,

        "materia_id": 2,

        "topico_id": 5,

        "titulo_topico": "Funções",

        "pergunta_avaliacao":
            "Explique o que é uma função em Python e qual a vantagem de utilizá-la."
    }
)


print(resultado)