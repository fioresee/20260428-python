titulo ="Cadastro de uma lista"
print(f"{titulo:^30}")
# lista vazia
numeros = []
#cadastro com while True / break
while True:
    n = int(input("Digite um número para adicioná-lo na lista ou digite zero para sair: "))
    if n == 0:
        break
    numeros.append(n)
print(numeros)

# imprimir a coleção com elementos lado a lado
# ex 8, 4, 6, 7,
for item in numeros:
    print(item, end=", ")

# falta tirar a última vírgula