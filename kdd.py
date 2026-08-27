# =============================================
# Trabalho Prático - KDD.py
# Colocando tudo em ordem e guardando
# =============================================

import time

# --- Definição dos algoritmos de ordenação ---

def bubbleSort(array):
    """Algoritmo de ordenação Bubble Sort"""
    for i in range(len(array)):
        for j in range(0, len(array) - i - 1):
            if array[j] > array[j + 1]:
                temp = array[j]
                array[j] = array[j + 1]
                array[j + 1] = temp

def selectionSort(array):
    """Algoritmo de ordenação Selection Sort"""
    for i in range(len(array)):
        min_idx = i
        for j in range(i + 1, len(array)):
            if array[min_idx] > array[j]:
                min_idx = j
        array[i], array[min_idx] = array[min_idx], array[i]

# --- Leitura do arquivo e extração de palavras ---

# 1. Criar variável do tipo lista
palavras = list()

# 2. Ler o conteúdo do arquivo linha a linha
with open("documento.txt", "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        # 3. Separar cada linha em palavras
        palavras_linha = linha.split()
        # 4. Atribuir cada palavra à lista
        for palavra in palavras_linha:
            palavras.append(palavra)

print(f"Total de palavras lidas: {len(palavras)}")
print(f"\nPalavras originais (primeiras 20):")
print(palavras[:20])

# --- Comparação de performance dos métodos ---

# Método 1: Bubble Sort
palavras_bubble = palavras.copy()
inicio_bubble = time.time()
bubbleSort(palavras_bubble)
fim_bubble = time.time()
tempo_bubble = fim_bubble - inicio_bubble

print(f"\n{'='*50}")
print(f"Bubble Sort - Tempo de execução: {tempo_bubble:.6f} segundos")
print(f"Primeiras 20 palavras ordenadas: {palavras_bubble[:20]}")

# Método 2: Selection Sort
palavras_selection = palavras.copy()
inicio_selection = time.time()
selectionSort(palavras_selection)
fim_selection = time.time()
tempo_selection = fim_selection - inicio_selection

print(f"\n{'='*50}")
print(f"Selection Sort - Tempo de execução: {tempo_selection:.6f} segundos")
print(f"Primeiras 20 palavras ordenadas: {palavras_selection[:20]}")

# Método 3: sort() nativo do Python
palavras_sort = palavras.copy()
inicio_sort = time.time()
palavras_sort.sort()
fim_sort = time.time()
tempo_sort = fim_sort - inicio_sort

print(f"\n{'='*50}")
print(f"sort() nativo - Tempo de execução: {tempo_sort:.6f} segundos")
print(f"Primeiras 20 palavras ordenadas: {palavras_sort[:20]}")

# --- Resumo comparativo ---
print(f"\n{'='*50}")
print("RESUMO COMPARATIVO DE PERFORMANCE:")
print(f"{'='*50}")
print(f"Bubble Sort:    {tempo_bubble:.6f} segundos")
print(f"Selection Sort: {tempo_selection:.6f} segundos")
print(f"sort() nativo:  {tempo_sort:.6f} segundos")
print(f"{'='*50}")

# --- Escolher o melhor método e salvar em arquivo ---
# O sort() nativo será sempre o mais rápido,
# mas para fins acadêmicos, vamos usar o que teve melhor performance

metodos = {
    "Bubble Sort": (tempo_bubble, palavras_bubble),
    "Selection Sort": (tempo_selection, palavras_selection),
    "sort() nativo": (tempo_sort, palavras_sort)
}

melhor_metodo = min(metodos, key=lambda k: metodos[k][0])
palavras_ordenadas = metodos[melhor_metodo][1]

print(f"\nMelhor método: {melhor_metodo}")

# Salvar palavras ordenadas em novo arquivo TXT
with open("palavras_ordenadas.txt", "w", encoding="utf-8") as arquivo_saida:
    for palavra in palavras_ordenadas:
        arquivo_saida.write(palavra + "\n")

print(f"Arquivo 'palavras_ordenadas.txt' criado com sucesso!")
print(f"Total de palavras gravadas: {len(palavras_ordenadas)}")