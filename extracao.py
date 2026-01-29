import pandas as pd

# Texto para analisar
texto = "O Nubank anunciou expansão em São Paulo."

print("--- PROCESSANDO COM INTELIGÊNCIA DE TEXTO ---")

# Simulando a extração que a IA faria (Lógica de busca)
palavras_chave = {
    "Nubank": "ORGANIZAÇÃO",
    "São Paulo": "LOCALIZAÇÃO"
}

entidades = []
for termo, categoria in palavras_chave.items():
    if termo in texto:
        entidades.append({"Texto": termo, "Categoria": categoria})

# Criando a tabela
df = pd.DataFrame(entidades)

print("\n=== RELATÓRIO DE ENTIDADES (VERSÃO 3.14) ===")
print(df)
