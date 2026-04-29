# coleçoes
# são variaveis de memoria que tem multiplos valores
# cada valor é chamado de item (ou elemento) que podem ser do mesmo tipo de dado
# ou tipos diferentes: homogêneas ou heterogêneas respectivamente
#
# toda coleção é um elemento iterável
# significa que pode ir de um em um que é percorrível
#
# varios tipos de coleçoes: LISTAS, CONJUNTOS(SET),
# TUPLAS, DICIONARIOS(formulario, chave/valor)
#
# LISTA
# Caracteristicas:
# poderosa, flexivel, performatica, conjuntos de comandos para a manipulação completos

#MUTAVEL: depois de criada a lista permite acrescentar, retirar e modificar elementos

# EXPANSIVEL: pode aumentar seu conjunto a partir de dados de outras listas

# ACEITA TIPOS DIFERENTES DE DADOS

# INDEXADA: cada elemento tem uma POSIÇÃO dentro da LISTA

# PERMITE DUPLICADOS

# ORDENAVEIS --> a ordenação natural so acontece se todos os elementos forem do mesmo tipo
# simbolo []

titulo = "listas"
print(f"{titulo:^30}")
lista= ["café", "água", "açucar"]
print(lista)

#se eu quisesse imprimir só o café
#entender como acessar cada elemento pelo indice
#toda coleção indexada começa no zero
lista= ["café", "água", "açucar", "canela", "café"]
print(lista)
 # 0       1        2         3         4
#"café", "água", "açucar", "canela", "café"
print(f"primeiro elemento: {lista[0]}")
print(f"segundo elemento: {lista[1]}")
print(f"tamanho da lista: {len(lista)}")
print(f"ultimo elemento: {lista[4]}")
print(f"ultimo elemento: {lista[len(lista)-1]}")

#como acrescentar itens em uma lista
# o metodo .append faz isso e acrescenta no final
lista.append("chantilly")
lista.append("especiarias")
print(lista)

#remover itens da lista
#usamos o metodo .pop()
#sem parametro remove do fim da lista
lista.pop()
print(lista)

#removendo o açucar
#remover um item especifico com o pop
lista.pop(2)
print(lista)

#ttodo elemento iteravel podemos percorrer atraves do FOR
for item in lista:
    print(item)

print("\n")
#percorrendo itens pelos indices da lista
for i in range (len(lista)):
    print(lista[i])