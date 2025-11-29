let numeroAtual = '0';
let numeroAnterior = '';
let operacao = null;
let operacaoSimbolo = '';
let aguardandoNovoNumero = false;

const displayResult = document.getElementById('result');
const displayExpression = document.getElementById('expression');

function atualizarDisplay() {
    displayResult.textContent = numeroAtual;
    if (numeroAnterior && operacao) {
        displayExpression.textContent = `${numeroAnterior} ${operacaoSimbolo}`;
    } else {
        displayExpression.textContent = '';
    }
}

function adicionarNumero(num) {
    if (aguardandoNovoNumero) {
        numeroAtual = num;
        aguardandoNovoNumero = false;
    } else {
        if (numeroAtual === '0' && num !== '0') {
            numeroAtual = num;
        } else if (numeroAtual !== '0') {
            numeroAtual += num;
        }
    }
    atualizarDisplay();
}

function adicionarPonto() {
    if (aguardandoNovoNumero) {
        numeroAtual = '0.';
        aguardandoNovoNumero = false;
    } else if (!numeroAtual.includes('.')) {
        numeroAtual += '.';
    }
    atualizarDisplay();
}

function setOperacao(op, simbolo) {
    document.querySelectorAll('.btn-operator').forEach(btn => btn.classList.remove('active'));
    
    if (operacao && !aguardandoNovoNumero) {
        calcular();
    }
    
    numeroAnterior = numeroAtual;
    operacao = op;
    operacaoSimbolo = simbolo;
    aguardandoNovoNumero = true;
    
    document.getElementById(`btn-${op === 'somar' ? 'add' : op === 'subtrair' ? 'subtract' : 'multiply'}`).classList.add('active');
    
    atualizarDisplay();
}

function limpar() {
    numeroAtual = '0';
    aguardandoNovoNumero = false;
    atualizarDisplay();
}

function limparTudo() {
    numeroAtual = '0';
    numeroAnterior = '';
    operacao = null;
    operacaoSimbolo = '';
    aguardandoNovoNumero = false;
    document.querySelectorAll('.btn-operator').forEach(btn => btn.classList.remove('active'));
    atualizarDisplay();
}

function apagarUltimo() {
    if (numeroAtual.length > 1) {
        numeroAtual = numeroAtual.slice(0, -1);
    } else {
        numeroAtual = '0';
    }
    atualizarDisplay();
}

function calcular() {
    if (!operacao || !numeroAnterior) return;

    const num1 = parseFloat(numeroAnterior);
    const num2 = parseFloat(numeroAtual);

    displayExpression.textContent = `${numeroAnterior} ${operacaoSimbolo} ${numeroAtual} =`;

    fetch('/calcular', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            operacao: operacao,
            num1: num1,
            num2: num2
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.error) {
            displayResult.textContent = 'Erro';
        } else {
            let resultado = data.resultado;
            if (Number.isInteger(resultado)) {
                numeroAtual = resultado.toString();
            } else {
                numeroAtual = parseFloat(resultado.toFixed(8)).toString();
            }
            displayResult.textContent = numeroAtual;
        }
        
        numeroAnterior = '';
        operacao = null;
        operacaoSimbolo = '';
        aguardandoNovoNumero = true;
        document.querySelectorAll('.btn-operator').forEach(btn => btn.classList.remove('active'));
    })
    .catch(error => {
        displayResult.textContent = 'Erro';
        console.error('Erro:', error);
    });
}

document.addEventListener('keydown', function(e) {
    if (e.key >= '0' && e.key <= '9') {
        adicionarNumero(e.key);
    } else if (e.key === '.') {
        adicionarPonto();
    } else if (e.key === '+') {
        setOperacao('somar', '+');
    } else if (e.key === '-') {
        setOperacao('subtrair', '−');
    } else if (e.key === '*') {
        setOperacao('multiplicar', '×');
    } else if (e.key === 'Enter' || e.key === '=') {
        calcular();
    } else if (e.key === 'Escape') {
        limparTudo();
    } else if (e.key === 'Backspace') {
        apagarUltimo();
    }
});
