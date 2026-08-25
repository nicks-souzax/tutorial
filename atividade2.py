num1: float = float(input("Digite o primeiro número: "))
num2: float = float(input("Digite o segundo número: "))

soma: float = num1 + num2
subtracao: float = num1 - num2
multiplicacao: float = num1 * num2

print(f"\nSoma: {soma}")
print(f"Subtração: {subtracao}")
print(f"Multiplicação: {multiplicacao}")

if num2 != 0:
    divisao: float = num1 / num2
    print(f"Divisão: {divisao}")
else:
    print("Divisão: Não é possível dividir por zero.")
