# Exercício 01
# Solicite 10 números inteiros ao usuário e armazene os números pares em uma lista, e
# os números ímpares em outra lista. Exiba as duas listas ao usuário.

i = 0
pares = []
impares = []
while i < 10:
    numero= int(input("Digite um número: "))
    if numero % 2 == 0:
        pares.append(numero)
    else:
        impares.append(numero)
    i= i + 1
print(f"Números pares: {pares}")
print(f"Números ímpares: {impares}")

# Exercício 02
# Preencha uma lista com 10 números inteiros digitados pelo usuário e exiba:
# a. A média aritmética dos números armazenados na lista.
# b. O somatório dos números pares armazenados na lista.


i = 0
num = []
soma = 0
pares = 0
while i < 10:
    numero= int(input("Digite um número: "))
    num.append(numero)
    soma = soma + numero
    i += 1
    if numero % 2 == 0:
        pares = pares + numero
print(f"Lista: {num}")
print(f"Soma dos números pares: {pares}")
print(f"Média de todos os elementos da lista: {soma/10}")


# Exercício 03
# Preencha uma lista com 20 números inteiros aleatórios sorteados entre 1 e 50 e exiba:
# a. a lista com todos os itens armazenados.
# b. o somatório de todos os números contidos na lista.
# c. o maior número da lista.
# d. o menor número da lista.


num = []
soma = 0
maior = 0
menor = 50
import random

for i in range(20):
    numero = random.randint(1,50)
    print(numero)
    num.append(numero)
    soma = soma + numero

    if numero > maior:
        maior = numero

    if numero < menor:
        menor = numero

print("\n")
print(f"Maior número digitado: {maior}")
print(f"Menor número digitado: {menor}")
print(f"A soma dos termos é: {soma}")
print(f"Lista: {num}")


# Exercício 04
# Solicite os nomes e as idades de 10 pessoas.
# Armazene os nomes em uma lista e as idades em outra lista.
# Na sequência, exiba os nomes de todas as pessoas que possuem idade maior ou igual a 18 anos.

nomes = []
idades = []


for i in range(1, 11):
    nome = input("Digite o nome: ")
    idade = int(input("Digite a idade: "))

    nomes.append(nome)
    idades.append(idade)


print("As pessoas que possuem idade +18 são:", end=" ")

for i in range(10):
    if idades[i] >= 18:
        print(nomes[i], end=", ")

