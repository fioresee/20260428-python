# Exercício 01

for i in range(1,51):
    print(i)


# Exercício 02

for i in range(200, 99, -1):
    print(i)


# Exercício 03

for i in range(1, 101):
    if i % 2 != 0:
        print(i)

# Exercício 04

import random

for i in range(20):
    n = random.randint(1, 50)
    print(n)

import math
from exercicicosaula11 import numero

# Exercício 05

for i in range(15):
    num = int(input("Digite um numero para caucular a raiz: "))
    raiz = math.sqrt(num)
    print(f"A raiz do número {num} é : {raiz}")

# Exercício 06

maior = 0
menor = 0

for i in range(1, 11):
    num = int(input("Digite um número positivo: "))
    i += 1

    if num > maior:
        maior = num
    if num < menor:
        menor = num

print(f"O maior número digitado foi: {maior}")
print(f"O menor número digitado foi: {menor}")


# Exercício 07 e 08

num = int(input("Digite um número inteiro positivo: "))
i = 0
div = 0
for i in range(i, num):
    i += 1
    if num % i == 0:
        print(i)
        div = div +1

if div <= 2:
    print('o número informado é primo')

# Exercício 09

num = int(input("Digite um número inteiro positivo: "))
# print(math.factorial(num))
fatorial = 1
for i in range(num, 1, -1):
    fatorial = fatorial * i
print(f"O fatorial do número digitado é: {fatorial}")

# Exercício 10

qtd_alunos = int(input("Quantos alunos há na turma? "))
qtd_notas = int(input("Quantas notas cada aluno possui? "))

for aluno in range(1, qtd_alunos + 1):
    soma = 0

    print(f"\nAluno {aluno}")

    for nota in range(1, qtd_notas + 1):
        valor = float(input(f"Digite a nota {nota}: "))
        soma += valor

    media = soma / qtd_notas
    print(f"Média do aluno {aluno}: {media:.2f}")