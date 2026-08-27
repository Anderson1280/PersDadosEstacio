# =============================================
# Microatividade 5 - Escrita em arquivo TXT
# =============================================

# 1. Abrir/criar o arquivo para escrita
arquivo = open("texto.txt", "w")

# 2. Criar uma lista
texto = list()

# 3. Adicionar frases à lista
texto.append("Esta é a primeira frase do nosso arquivo.\n")
texto.append("Python é uma linguagem de programação poderosa.\n")
texto.append("Persistência de dados é essencial para qualquer aplicação.\n")
texto.append("Estamos aprendendo a manipular arquivos em Python.\n")
texto.append("Esta é a última frase do arquivo.\n")

# 4. Escrever o conteúdo da lista no arquivo
for linha in texto:
    arquivo.write(linha)

# Fechar o arquivo
arquivo.close()

print("Arquivo 'texto.txt' criado com sucesso!")
print("Conteúdo gravado:")
for linha in texto:
    print(linha.strip())