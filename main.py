from workflows.graph import app
import traceback

# =====================================================
# ESTADO INICIAL DO WORKFLOW
# =====================================================

estado = {
    "student_id": 1,
    "message": "",
    "response": "",
    "materia_id": None,
    "current_subject": None,
    "current_topic": None,
    "completed_topics": [],
    "conversation_history": [],
    "next_agent": "",
    "last_agent": None
}

# =====================================================
# EXECUÇÃO DO SISTEMA
# =====================================================

print("=" * 60)
print("PLATAFORMA DIGITAL DE ENSINO - MULTI AGENTES")
print("=" * 60)

print("""
Comandos:

- Digite sua mensagem normalmente.
- Digite 'sair' para encerrar.

Matérias disponíveis:

1 - Banco de Dados
2 - Python
3 - Algoritmos
4 - Engenharia de Software
""")

while True:

    mensagem = input("\nAluno: ").strip()

    if mensagem.lower() == "sair":
        print("\nSistema encerrado.")
        break

    estado["message"] = mensagem

    try:

        estado = app.invoke(estado)

        print("\n" + "=" * 60)
        print("Assistente:")
        print(estado.get("response", "Sem resposta"))

        print("\nInformações do Workflow:")
        print(f"Agente utilizado: {estado.get('last_agent')}")
        print(f"Matéria atual: {estado.get('current_subject')}")
        print(f"Matéria ID: {estado.get('materia_id')}")
        print(f"Próximo agente: {estado.get('next_agent')}")

        print("=" * 60)

    except Exception:

        print("\n" + "=" * 60)
        print("ERRO DURANTE EXECUÇÃO")
        print("=" * 60)

        traceback.print_exc()

        print("=" * 60)