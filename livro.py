class Livro:
    def __init__(self, titulo, autor, estoque):
        self.titulo = titulo
        self.autor = autor
        self._estoque = 0  # inicializa com 0
        self.estoque = estoque  # usa o setter para validar

    @property
    def estoque(self):
        return self._estoque

    @estoque.setter
    def estoque(self, valor):
        if valor < 0:
            raise ValueError("O estoque não pode ser negativo.")
        self._estoque = valor

    def __str__(self):
        return f"{self.titulo} por {self.autor} - Estoque: {self.estoque}"

# Exemplo de uso
livro = Livro("1984", "George Orwell", 10)
print(livro)

# Tentando definir um estoque negativo
try:
    livro.estoque = -5
except ValueError as e:
    print(f"Erro: {e}")