
num1 = float(input("Digite um número: "))
num2 = float(input("Digite outro número: "))

soma = num1 + num2
subtracao = num1 - num2
multiplicacao = num1 * num2

print("\n--- Resultados ---")
print("Soma:", soma)
print("Subtração:", subtracao)
print("Multiplicação:", multiplicacao)


if num2 != 0:
    divisao = num1 / num2
    div_inteira = num1 // num2
    resto = num1 % num2

    print("Divisão:", divisao)
    print("Divisão inteira:", div_inteira)
    print("Resto:", resto)
else:
    print("Divisão: impossível (divisão por zero)")
    print("Divisão inteira: impossível (divisão por zero)")
    print("Resto: impossível (divisão por zero)")