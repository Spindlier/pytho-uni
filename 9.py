valor_hora = float(input("Qual o valor da hora trabalhada? R$ "))
tempo = int(input("Quantas horas trabalhadas no mês? "))

salario_bruto = valor_hora * tempo
desconto = salario_bruto * 0.11
salario_liquido = salario_bruto - desconto

print("\n--- Folha de Pagamento ---")
print(f"Salário bruto: R$ {salario_bruto:.2f}")
print(f"Desconto INSS (11%): R$ {desconto:.2f}")
print(f"Salário líquido: R$ {salario_liquido:.2f}")
