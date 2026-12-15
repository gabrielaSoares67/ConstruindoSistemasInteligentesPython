import pandas as pd  # pyright: ignore[reportMissingImports]

#EX1
df = pd.read_csv("vendas.csv", encoding="utf-8")

df["categoria"] = df["categoria"].fillna("Não informada")

df["valor_total"] = df["quantidade"] * df["preco_unitario"]

#EX2
print(df[["produto", "valor_total"]])

#EX3
# Vendas acima de R$ 20
print(df[df["valor_total"] > 20])

# Somente vendas de caneta
print(df[df["produto"] == "Caneta"])

#EX4
unidades = (
    df.groupby("produto")["quantidade"]
    .sum()
    .sort_values(ascending=False)
)

print(unidades)

#EX5
receita = (
    df.groupby("categoria")["valor_total"]
    .sum()
    .sort_values(ascending=False)
)

print(receita)

#EX6
vendas_acima_20 = df[df["valor_total"] > 20]

vendas_acima_20.to_csv(
    "vendas_acima_20.csv",
    index=False,
    encoding="utf-8-sig"
)

print("Arquivo salvo com sucesso!")