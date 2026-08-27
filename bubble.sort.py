# =============================================
# Microatividade 2 - Bubble Sort
# =============================================

def bubbleSort(array):
    for i in range(len(array)):
        for j in range(0, len(array) - i - 1):
            if array[j] > array[j + 1]:
                temp = array[j]
                array[j] = array[j + 1]
                array[j + 1] = temp

# Declaração do array com 15 números
numeros = [45, 12, 78, 3, 56, 99, 23, 67, 8, 34, 11, 89, 42, 60, 17]

print("Array original:")
print(numeros)

# Aplicando o Bubble Sort
bubbleSort(numeros)

print("\nArray ordenado com Bubble Sort:")
print(numeros)