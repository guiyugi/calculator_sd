# Importa o cliente XML-RPC para consumir métodos remotos
import xmlrpc.client

# Cria a conexão com o servidor rodando no localhost, porta 20064
proxy = xmlrpc.client.ServerProxy("http://localhost:20064/")

print("=== CALCULADORA RPC ===")
print("Digite 'parar' a qualquer momento para sair\n")

while True:
    # Menu de escolha
    print("Escolha uma operação:")
    print("1 - Somar")
    print("2 - Multiplicar")
    print("3 - Subtrair")
    opcao = input("Digite sua opção (1, 2 ou 3): ")
    
    # Verifica se o usuário quer sair
    if opcao.lower() == 'parar':
        print("\n👋 Até logo!")
        break
    
    if opcao in ["1", "2", "3"]:
        entrada1 = input("Digite o primeiro número: ")
        if entrada1.lower() == 'parar':
            print("\n👋 Até logo!")
            break
            
        entrada2 = input("Digite o segundo número: ")
        if entrada2.lower() == 'parar':
            print("\n👋 Até logo!")
            break
        
        try:
            num1 = float(entrada1)
            num2 = float(entrada2)
            
            if opcao == "1":
                resultado = proxy.somar(num1, num2)
                print(f"\n✅ Resultado: {num1} + {num2} = {resultado}\n")
            elif opcao == "2":
                resultado = proxy.multiplicar(num1, num2)
                print(f"\n✅ Resultado: {num1} × {num2} = {resultado}\n")
            elif opcao == "3":
                resultado = proxy.subtrair(num1, num2)
                print(f"\n✅ Resultado: {num1} - {num2} = {resultado}\n")
        except ValueError:
            print("\n❌ Erro: Digite números válidos!\n")
        except Exception as e:
            print(f"\n❌ Erro ao conectar com o servidor: {e}\n")
    else:
        print("\n❌ Opção inválida! Escolha 1, 2 ou 3.\n")