from collections import defaultdict, deque


class MemoryManager:

    def __init__(self, limite=10):

        self.limite = limite


        # Memória global do aluno
        # usada pelo orquestrador

        self.memoria_global = defaultdict(
            lambda: deque(maxlen=self.limite)
        )


        # Memória isolada por matéria
        # usada pelos especialistas

        self.memoria_materia = defaultdict(
            lambda: defaultdict(
                lambda: deque(maxlen=self.limite)
            )
        )



    # ======================================================
    # MEMÓRIA GLOBAL
    # ======================================================

    def adicionar_mensagem_global(
        self,
        aluno_id,
        mensagem
    ):

        self.memoria_global[aluno_id].append(
            mensagem
        )



    def buscar_memoria_global(
        self,
        aluno_id
    ):

        return list(
            self.memoria_global[aluno_id]
        )



    # ======================================================
    # MEMÓRIA POR MATÉRIA
    # ======================================================

    def adicionar_mensagem_materia(
        self,
        aluno_id,
        materia_id,
        mensagem
    ):

        self.memoria_materia[aluno_id][materia_id].append(
            mensagem
        )



    def buscar_memoria_materia(
        self,
        aluno_id,
        materia_id
    ):

        return list(
            self.memoria_materia[aluno_id][materia_id]
        )



    def limpar_memoria_materia(
        self,
        aluno_id,
        materia_id
    ):

        self.memoria_materia[aluno_id][materia_id].clear()



# Instância única

memory_manager = MemoryManager()