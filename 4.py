from datetime import date

ano_nasc = int(input("Digite o ano do seu nascimento:  "))

ano_atual  =  date.today().year

idade_atual = ano_atual - ano_nasc

print(f"Você tem {idade_atual} anos.")

