import datetime

class AbreFechaArquivo:
    def __init__(self, nome_arquivo):
        self.nome_arquivo = nome_arquivo
        self.arquivo = None

    def __enter__(self):
        # Abre o arquivo e registra a hora de início
        self.arquivo = open(self.nome_arquivo, 'a')
        self.arquivo.write(f'--- Começo: {datetime.datetime.now()} ---\n')
        return self.arquivo  # Retorna o objeto do arquivo para uso no bloco 'with'

    def __exit__(self, exc_type, exc_val, exc_tb):
        # Registra a hora de fim e fecha o arquivo
        self.arquivo.write(f'--- Fim: {datetime.datetime.now()} ---\n')
        self.arquivo.close()

# Exemplo de uso
# Ao entrar no bloco 'with', o método __enter__ é chamado.
# A variável 'f' recebe o objeto do arquivo retornado por __enter__.
with AbreFechaArquivo('log.txt') as f:
    f.write('Esta é uma linha escrita dentro do bloco with.\n')
    f.write('Outra linha para o arquivo.\n')

print("Operação concluída. Verifique o arquivo 'log.txt'.")