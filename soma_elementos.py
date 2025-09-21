# Algorítimo de soma de elementos Constante Theta(1)
def soma_elementos_constante(n: int) -> int:
    soma = (n + 1) # Constante O(1)
    soma = n * soma # Constante O(1)
    soma = soma / 2 # Constante O(1)
    return soma # Constante O(1)

resultado = soma_elementos_constante(4)
print(resultado)
