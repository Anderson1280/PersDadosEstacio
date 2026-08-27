# =============================================
# Microatividade 3 - Selection Sort
# =============================================

# Array com 15 números inteiros desordenados
array = [45, 12, 78, 3, 56, 99, 23, 67, 8, 34, 11, 89, 42, 60, 17]

print("Array original:")
print(array)

# Selection Sort
for i in range(len(array)):
    min_idx = i
    for j in range(i + 1, len(array)):
        if array[min_idx] > array[j]:
            min_idx = j
    # Troca de valores
    array[i], array[min_idx] = array[min_idx], array[i]

print("\nArray ordenado com Selection Sort:")
print(array)
