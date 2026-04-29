# há uma outra estrutura de repetição para saber de antemão quantas repetiçoes vamos ter:
# --> percorre elementos iteráveis

titulo = "Estrutura de Repetição FOR"
print(f"{titulo:^30}")
titulo = "TABUADA"
print(f"{titulo:^30}")

n = int(input("Insira um numero inteiro para fazer a tabuada: "))
for numero in (1,2,3,4,5,6,7,8,9,10):
    tabuada = n * numero
    print(f'{n} X {numero} = {tabuada}')

for i in range(1,6): # O range não pega o último número. Ele pega sempre um antes. Ex.: for i in range(1,6) vai printar do 1 ao 5.
    print(f'{i}')