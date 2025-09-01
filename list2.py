# contador = 0
# while contador <= 100:
#     print(contador)
#     contador += 1

# limite = int(input("Digite o limite N: "))
# contador = 0
# while contador <= limite:
#     print(contador)
#     contador += 1

# print("Operação - Adição!")

# continuar = "s"
# while continuar.lower() == "s":
#     num1 = int(input("Digite um número: "))
#     num2 = int(input("Digite outro número: "))
#     resultado = num1 + num2
#     print(f"{num1} + {num2} = {resultado}\n")
#     continuar = input("Deseja realizar mais uma soma? [S ou N]\nResposta: ")

# a = 0
# b = 1
# while a <= 500:
#     print(a)
#     a, b = b, a + b
# print(a)  

# n = int(input("Quantos números você deseja inserir? "))
# numeros = []

# for i in range(n):
#     num = float(input(f"Digite o número {i+1}: "))
#     numeros.append(num)

# menor = min(numeros)
# maior = max(numeros)
# soma = sum(numeros)

# print(f"Menor valor: {menor}")
# print(f"Maior valor: {maior}")
# print(f"Soma dos valores: {soma}")

# n = int(input("Quantos números você deseja inserir? "))
# numeros = []

# for i in range(n):
#     while True:
#         num = float(input(f"Digite o número {i+1} (entre 0 e 1000): "))
#         if 0 <= num <= 1000:
#             numeros.append(num)
#             break
#         else:
#             print("Valor inválido! Digite um número entre 0 e 1000.")

# menor = min(numeros)
# maior = max(numeros)
# soma = sum(numeros)

# print(f"Menor valor: {menor}")
# print(f"Maior valor: {maior}")
# print(f"Soma dos valores: {soma}")

# while True:
#     nome = input("Digite seu nome: ")
#     if len(nome) > 3:
#         break
#     else:
#         print("Nome deve ter mais que 3 caracteres.")

# while True:
#     idade = int(input("Digite sua idade: "))
#     if 0 <= idade <= 150:
#         break
#     else:
#         print("Idade deve estar entre 0 e 150.")

# while True:
#     salario = float(input("Digite seu salário: "))
#     if salario > 0:
#         break
#     else:
#         print("Salário deve ser maior que zero.")

# while True:
#     sexo = input("Digite seu sexo [f/m]: ").lower()
#     if sexo in ['f', 'm']:
#         break
#     else:
#         print("Sexo deve ser 'f' ou 'm'.")

# while True:
#     estado_civil = input("Digite seu estado civil [s/c/v/d]: ").lower()
#     if estado_civil in ['s', 'c', 'v', 'd']:
#         break
#     else:
#         print("Estado civil deve ser 's', 'c', 'v' ou 'd'.")

# print("Informações validadas com sucesso!")

# num = int(input("Digite um número inteiro: "))
# if num < 2:
#     print(f"{num} não é primo.")
# else:
#     eh_primo = True
#     for i in range(2, num):
#         if num % i == 0:
#             eh_primo = False
#             break
#     if eh_primo:
#         print(f"{num} é primo.")
#     else:
#         print(f"{num} não é primo.")