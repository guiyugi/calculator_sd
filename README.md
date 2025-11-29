# Calculadora RPC com Interface Web

Sistema de calculadora distribuída usando XML-RPC com interface web moderna.

## 🚀 Como executar

### Opção 1: Script automático (recomendado)
```bash
./iniciar.fish
```

### Opção 2: Manual

1. **Ativar ambiente virtual:**
```bash
source venv/bin/activate.fish
```

2. **Iniciar servidor RPC (terminal 1):**
```bash
python server.py
```

3. **Iniciar servidor web (terminal 2):**
```bash
python web_server.py
```

4. **Abrir no navegador:**
```
http://localhost:5000
```

## 📁 Estrutura do Projeto

- `server.py` - Servidor XML-RPC com operações matemáticas
- `client.py` - Cliente de terminal
- `web_server.py` - Servidor Flask para interface web
- `templates/index.html` - Interface da calculadora
- `venv/` - Ambiente virtual Python
- `iniciar.fish` - Script para iniciar tudo automaticamente

## 🧮 Operações disponíveis

- ➕ Soma
- ✖️ Multiplicação
- ➖ Subtração

## 🛠️ Tecnologias

- Python XML-RPC
- Flask
- HTML/CSS/JavaScript

## Disciplina

Projeto desenvolvido para a disciplina de Sistemas Distribuídos do curso de Ciência da Computação UESPI - Parnaíba.
