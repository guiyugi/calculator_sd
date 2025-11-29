from flask import Flask, render_template, request, jsonify
import xmlrpc.client

app = Flask(__name__)

# Rota principal que serve a página HTML
@app.route('/')
def index():
    return render_template('index.html')

# Rota que recebe as requisições de cálculo
@app.route('/calcular', methods=['POST'])
def calcular():
    try:
        # Conecta com o servidor RPC
        proxy = xmlrpc.client.ServerProxy("http://localhost:20064/")
        
        # Pega os dados do JSON enviado pelo frontend
        dados = request.get_json()
        operacao = dados['operacao']
        num1 = dados['num1']
        num2 = dados['num2']
        
        # Chama o método apropriado no servidor RPC
        if operacao == 'somar':
            resultado = proxy.somar(num1, num2)
        elif operacao == 'multiplicar':
            resultado = proxy.multiplicar(num1, num2)
        elif operacao == 'subtrair':
            resultado = proxy.subtrair(num1, num2)
        else:
            return jsonify({'error': 'Operação inválida'}), 400
        
        # Retorna o resultado em formato JSON
        return jsonify({'resultado': resultado})
    
    except Exception as e:
        return jsonify({'error': f'Erro ao processar: {str(e)}'}), 500

if __name__ == '__main__':
    print("Servidor web iniciado em http://localhost:5000")
    print("Certifique-se de que o servidor RPC está rodando na porta 20064")
    app.run(debug=True, port=5000)
