# Algorítimo de soma de elementos Constante Theta(1)
def soma_elementos_constante(n: int) -> int:
    soma = (n + 1) # Constante O(1)
    soma = n * soma # Constante O(1)
    soma = soma / 2 # Constante O(1)
    return soma # Constante O(1)



# Algorítimo de soma de elementos Constante Linear Theta(n)
# Possui um T(n), complexidade de tempo mais elevado comparado ao constante
def soma_elementos_linear(n: int):
    soma = 0 # Constante O(1)

    for i in range(0, n + 1): # Linear O(n) 
        soma += i   # Linear O(n) 
    return soma  # Constante O(1)

