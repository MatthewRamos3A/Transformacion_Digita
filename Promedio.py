def calcular_promedio(lista):
    """
    Calcula el promedio de una lista de números.

    Parámetros:
    lista (list): Lista de valores numéricos.

    Retorna:
    float: Promedio de los números.
    """

    return sum(lista) / len(lista)

numeros = [10, 8, 9, 7, 6]
print("El promedio es:", calcular_promedio(numeros))