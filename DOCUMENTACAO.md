# Calculadora RPC - Documentação

## Descrição

Este projeto implementa uma calculadora distribuída utilizando **XML-RPC** (Remote Procedure Call) com uma interface web moderna. O sistema permite realizar operações matemáticas básicas (soma, subtração e multiplicação) através de chamadas remotas.

---

## Arquitetura do Sistema

```
┌─────────────────┐     HTTP      ┌─────────────────┐    XML-RPC    ┌─────────────────┐
│   Interface     │ ────────────► │   Servidor      │ ────────────► │   Servidor      │
│   Web (HTML)    │ ◄──────────── │   Flask         │ ◄──────────── │   RPC           │
│   Porta: 5000   │    JSON       │   (web_server)  │    Resposta   │   Porta: 20064  │
└─────────────────┘               └─────────────────┘               └─────────────────┘
        │                                                                   ▲
        │                                                                   │
        └─────────────────────────── OU ────────────────────────────────────┘
                              Cliente Terminal
                                (client.py)
```

---

## Estrutura de Arquivos

```
sd_trabalho/
├── server.py           # Servidor XML-RPC (backend das operações)
├── client.py           # Cliente de terminal
├── web_server.py       # Servidor Flask (ponte entre web e RPC)
├── templates/
│   └── index.html      # Interface HTML da calculadora
├── static/
│   ├── style.css       # Estilos CSS
│   └── script.js       # Lógica JavaScript
├── venv/               # Ambiente virtual Python
├── iniciar.fish        # Script para iniciar os servidores
└── DOCUMENTACAO.md     # Este arquivo
```

---

## Arquivos e Suas Funções

### `server.py` - Servidor RPC

Responsável por expor as operações matemáticas via XML-RPC.

**Classe:** `RPC`

**Métodos disponíveis:**
| Método | Parâmetros | Retorno | Descrição |
|--------|------------|---------|-----------|
| `somar(num1, num2)` | dois números | número | Retorna a soma de num1 + num2 |
| `subtrair(num1, num2)` | dois números | número | Retorna a subtração de num1 - num2 |
| `multiplicar(num1, num2)` | dois números | número | Retorna a multiplicação de num1 × num2 |

**Porta:** 20064

---

### `web_server.py` - Servidor Web Flask

Servidor que serve a interface web e faz a ponte entre o frontend e o servidor RPC.

**Rotas:**
| Rota | Método | Descrição |
|------|--------|-----------|
| `/` | GET | Retorna a página HTML da calculadora |
| `/calcular` | POST | Recebe operação e números, chama o RPC e retorna o resultado |

**Porta:** 5000

**Exemplo de requisição para `/calcular`:**
```json
{
    "operacao": "somar",
    "num1": 10,
    "num2": 5
}
```

**Resposta:**
```json
{
    "resultado": 15
}
```

---

### `client.py` - Cliente de Terminal

Cliente interativo para usar a calculadora via linha de comando.

**Funcionalidades:**
- Menu interativo para escolher operações
- Loop infinito até digitar "parar"
- Validação de entrada

---

### `templates/index.html` - Interface Web

Página HTML que exibe a calculadora visual.

**Elementos:**
- Display com expressão e resultado
- Teclado numérico (0-9)
- Botões de operação (+, −, ×)
- Botões de função (AC, C, ⌫)
- Botão igual (=)

---

### `static/style.css` - Estilos

Estilos CSS para a interface da calculadora.

**Classes principais:**
| Classe | Descrição |
|--------|-----------|
| `.calculator` | Container principal da calculadora |
| `.display` | Área do visor |
| `.btn-number` | Botões numéricos |
| `.btn-operator` | Botões de operação (+, −, ×) |
| `.btn-function` | Botões de função (AC, C, ⌫) |
| `.btn-equal` | Botão igual |

---

### `static/script.js` - Lógica JavaScript

Lógica do frontend da calculadora.

**Funções principais:**
| Função | Descrição |
|--------|-----------|
| `adicionarNumero(num)` | Adiciona dígito ao número atual |
| `adicionarPonto()` | Adiciona ponto decimal |
| `setOperacao(op, simbolo)` | Define a operação a ser realizada |
| `calcular()` | Envia requisição ao servidor e exibe resultado |
| `limpar()` | Limpa apenas o número atual (C) |
| `limparTudo()` | Reseta completamente a calculadora (AC) |
| `apagarUltimo()` | Apaga o último dígito (⌫) |

**Atalhos de teclado:**
| Tecla | Ação |
|-------|------|
| 0-9 | Digita números |
| . | Ponto decimal |
| + | Soma |
| - | Subtração |
| * | Multiplicação |
| Enter ou = | Calcular |
| Escape | Limpar tudo (AC) |
| Backspace | Apagar último dígito |

---

## Como Executar

### Pré-requisitos
- Python 3.x
- Flask (`pip install flask --break-system-packages`)

### Opção 1: Script automático
```bash
./iniciar.fish
```

### Opção 2: Manual

1. **Iniciar servidor RPC (terminal 1):**
```bash
python server.py
```

2. **Iniciar servidor web (terminal 2):**
```bash
python web_server.py
```

3. **Acessar no navegador:**
```
http://localhost:5000
```

### Usar via terminal
```bash
python client.py
```

---

## Fluxo de uma Operação

1. Usuário clica em números e operação na interface web
2. JavaScript captura os valores e envia POST para `/calcular`
3. Flask recebe a requisição e conecta ao servidor RPC
4. Servidor RPC executa a operação matemática
5. Resultado retorna pelo mesmo caminho até a interface

---

## Tecnologias Utilizadas

- **Python** - Linguagem principal
- **XML-RPC** - Protocolo de chamada remota
- **Flask** - Framework web
- **HTML/CSS/JavaScript** - Interface frontend

---

## Autores

Projeto desenvolvido para a disciplina de Sistemas Distribuídos.
