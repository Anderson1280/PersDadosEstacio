# =============================================
# Microatividade 4 - Leitura de arquivo TXT
# =============================================

# 1. Abrir o arquivo com open()
arquivo = open("loremipsum.txt", "r")

# 2. Imprimir todo o conteúdo
print("=== Conteúdo completo do arquivo ===")
conteudo = arquivo.read()
print(conteudo)

# Fechar e reabrir para ler novamente
arquivo.close()
arquivo = open("loremipsum.txt", "r")

# 3. Imprimir apenas a primeira linha
print("\n=== Primeira linha do arquivo ===")
primeira_linha = arquivo.readline()
print(primeira_linha.strip())

# Fechar e reabrir para ler novamente
arquivo.close()
arquivo = open("loremipsum.txt", "r")

# 4. Imprimir os 3 primeiros caracteres
print("\n=== Primeiros 3 caracteres do arquivo ===")
tres_caracteres = arquivo.read(3)
print(tres_caracteres)

arquivo.close()

# 5. Usando a instrução "with"
print("\n=== Conteúdo usando 'with' ===")
with open("loremipsum.txt", "r") as arquivo_with:
    conteudo_with = arquivo_with.read()
    print(conteudo_with)