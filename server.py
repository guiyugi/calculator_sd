# Importa a classe responsável por criar um servidor XML-RPC
from xmlrpc.server import SimpleXMLRPCServer

# Classe que implementa o serviço RPC
class RPC:

    # Lista de métodos que serão expostos para acesso remoto via RPC
    _metodos_rpc = ['somar', 'multiplicar', 'subtrair']

    # Construtor: é chamado quando o servidor é criado
    def __init__(self, direcao):
        # Cria o servidor XML-RPC escutando no endereço especificado
        self._servidor = SimpleXMLRPCServer(direcao, allow_none=True)

        # Registra funções de introspecção (permite listar métodos disponíveis)
        self._servidor.register_introspection_functions()

        # Percorre a lista de métodos e registra cada um deles no servidor
        for metodo in self._metodos_rpc:
            # getattr pega a função pelo nome (string) e a registra no servidor
            self._servidor.register_function(getattr(self, metodo))

    # Método que realiza a soma de dois números
    def somar(self, num1, num2):
        return num1 + num2
    
    # Método que realiza a multiplicação de dois números
    def multiplicar(self, num1, num2):
        return num1 * num2
    
    # Método que realiza a subtração de dois números
    def subtrair(self, num1, num2):
        return num1 - num2

    # Função para iniciar o servidor e deixá-lo rodando indefinidamente
    def iniciar_servidor(self):
        self._servidor.serve_forever()

# -onto de entrada do programa
if __name__ == '__main__':
    # Instancia o servidor no localhost e porta 20064
    rpc = RPC(('', 20064))

    print("Servidor RPC iniciado...")
    
    # Inicia o servidor
    rpc.iniciar_servidor()