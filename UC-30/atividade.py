import random

# 1) Criando a lista numeros
numeros = [91, 34, 67, 15, 82]

# Mostrando a lista original
print("Lista original:", numeros)

# Ordenando em ordem crescente
numeros.sort()
print("Lista em ordem crescente:", numeros)

# Ordenando em ordem decrescente
numeros.sort(reverse=True)
print("Lista em ordem decrescente:", numeros)


# 2) Criando a segunda lista
dados = [80, 7, 10, 9, 19]

# Embaralhando os elementos
random.shuffle(dados)

print("Lista embaralhada:", dados)


# 3) Desafio – terceira lista
lista3 = [12, 45, 3, 29, 18, 7]

print("\nLista 3 original:", lista3)

# Ordem crescente
lista3.sort()
print("Lista 3 em ordem crescente:", lista3)

# Ordem decrescente
lista3.sort(reverse=True)
print("Lista 3 em ordem decrescente:", lista3)

# Embaralhando
random.shuffle(lista3)
print("Lista 3 embaralhada:", lista3)