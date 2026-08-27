# =============================================
# Microatividade 1 - Ordenação com sort()
# =============================================

# --- Array de números inteiros ---
numeros = [45, 12, 78, 3, 56, 99, 23, 67, 8, 34, 11, 89, 42, 60, 17]

print("Array original (números):")
print(numeros)

# Ordenação crescente
numeros.sort()
print("\nOrdenado de forma crescente:")
print(numeros)

# Ordenação decrescente
numeros.sort(key=None, reverse=True)
print("\nOrdenado de forma decrescente:")
print(numeros)

# --- Array de strings ---
pessoas = [
    {"nome": "Carlos", "dataNascimento": "15/03/1990", "cpf": "123.456.789-00", "rg": "12.345.678-9"},
    {"nome": "Ana", "dataNascimento": "22/07/1985", "cpf": "987.654.321-00", "rg": "98.765.432-1"},
    {"nome": "Bruno", "dataNascimento": "10/11/1992", "cpf": "456.789.123-00", "rg": "45.678.912-3"},
    {"nome": "Diana", "dataNascimento": "05/01/1988", "cpf": "321.654.987-00", "rg": "32.165.498-7"},
    {"nome": "Eduardo", "dataNascimento": "30/09/1995", "cpf": "789.123.456-00", "rg": "78.912.345-6"},
]

# Ordenar por nome (crescente)
pessoas_ordenadas = pessoas.copy()
pessoas_ordenadas.sort(key=lambda p: p["nome"])
print("\n--- Pessoas ordenadas por nome (crescente) ---")
for p in pessoas_ordenadas:
    print(f"Nome: {p['nome']}, Nasc: {p['dataNascimento']}, CPF: {p['cpf']}, RG: {p['rg']}")

# Ordenar por nome (decrescente)
pessoas_ordenadas.sort(key=lambda p: p["nome"], reverse=True)
print("\n--- Pessoas ordenadas por nome (decrescente) ---")
for p in pessoas_ordenadas:
    print(f"Nome: {p['nome']}, Nasc: {p['dataNascimento']}, CPF: {p['cpf']}, RG: {p['rg']}")