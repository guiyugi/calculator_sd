#!/usr/bin/env fish

# Script para iniciar a calculadora RPC com interface web

echo "🚀 Iniciando Calculadora RPC..."
echo ""

# Ativa o ambiente virtual
source venv/bin/activate.fish

# Inicia o servidor RPC em background
echo "📡 Iniciando servidor RPC na porta 20064..."
python server.py &
set SERVER_PID $last_pid
sleep 2

# Inicia o servidor web
echo "🌐 Iniciando servidor web em http://localhost:5000..."
echo ""
echo "✨ Abra seu navegador em: http://localhost:5000"
echo ""
echo "Pressione Ctrl+C para parar os servidores"
echo ""

python web_server.py

# Quando o usuário pressionar Ctrl+C, mata o servidor RPC
kill $SERVER_PID 2>/dev/null
echo ""
echo "👋 Servidores encerrados!"
