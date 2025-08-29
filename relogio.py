class Relogio:
    def __init__(self, hora, minuto):
        if not isinstance(hora, int) or not isinstance(minuto, int):
            raise TypeError("Hora e minuto devem ser inteiros.")
        if not (0 <= hora < 24):
            raise ValueError("Hora deve estar entre 0 e 23.")
        if not (0 <= minuto < 60):
            raise ValueError("Minuto deve estar entre 0 e 59.")
        
        self.hora = hora
        self.minuto = minuto

    def __str__(self):
        return f"{self.hora:02d}:{self.minuto:02d}"

# Testes
try:
    relogio1 = Relogio(9, 5)
    print(relogio1)  # Esperado: 09:05

    relogio2 = Relogio(23, 59)
    print(relogio2)  # Esperado: 23:59

    relogio_invalido = Relogio(25, 10)  # Deve lançar erro
except Exception as e:
    print(f"Erro capturado: {e}")
