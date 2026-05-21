import sys


def soma(a, b):
    return a + b


def subtracao(a, b):
    return a - b


def multiplicacao(a, b):
    return a * b


def divisao(a, b):
    if b == 0:
        raise ValueError("Divisão por zero não é permitida.")
    return a / b


OPERACOES = {
    "soma": soma,
    "subtracao": subtracao,
    "multiplicacao": multiplicacao,
    "divisao": divisao,
}


def main():
    if len(sys.argv) != 4:
        print("Uso: python calculadora.py <operacao> <num1> <num2>")
        sys.exit(1)

    operacao = sys.argv[1]
    try:
        a = float(sys.argv[2])
        b = float(sys.argv[3])
    except ValueError:
        print("Erro: num1 e num2 devem ser números.")
        sys.exit(1)

    if operacao not in OPERACOES:
        print(f"Operação desconhecida: {operacao}")
        print(f"Disponíveis: {', '.join(OPERACOES)}")
        sys.exit(1)

    try:
        resultado = OPERACOES[operacao](a, b)
        print(f"Resultado: {resultado}")
    except ValueError as e:
        print(f"Erro: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
