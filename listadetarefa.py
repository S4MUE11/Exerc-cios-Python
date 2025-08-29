class ListaDeTarefas:
    def __init__(self):
        self._tarefas = []

    def adicionar(self, tarefa):
        self._tarefas.append(tarefa)

    def __len__(self):
        return len(self._tarefas)

    def __getitem__(self, index):
        return self._tarefas[index]

    def __iter__(self):
        return iter(self._tarefas)

# Exemplo de uso
lista = ListaDeTarefas()
lista.adicionar("Comprar leite")
lista.adicionar("Lavar a louça")
lista.adicionar("Passear com o cachorro")

# Usando len()
print(f"Número de tarefas: {len(lista)}")

# Usando tarefas[i]
print(f"A primeira tarefa é: {lista[0]}")
print(f"A segunda tarefa é: {lista[1]}")

# Usando for
print("Minhas tarefas:")
for tarefa in lista:
    print(f"- {tarefa}")