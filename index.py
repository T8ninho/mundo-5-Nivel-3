import pandas as pd
import numpy as np

# ---------------------------------------------------------
# 1) Ler o arquivo CSV
# ---------------------------------------------------------
df = pd.read_csv("dados.csv", sep=";")

# ---------------------------------------------------------
# 2) Verificar importação
# ---------------------------------------------------------
print("INFO DO DF:")
print(df.info())

print("\nPRIMEIRAS LINHAS:")
print(df.head())

print("\nÚLTIMAS LINHAS:")
print(df.tail())

# ---------------------------------------------------------
# 3) Criar uma cópia do dataset
# ---------------------------------------------------------
df2 = df.copy()

# ---------------------------------------------------------
# 4) Substituir valores nulos da coluna Calories por 0
# ---------------------------------------------------------
df2["Calories"] = df2["Calories"].fillna(0)
print("\nApós substituir Calories nulos por 0:")
print(df2)

# ---------------------------------------------------------
# 5) Substituir valores nulos da coluna Date por ‘1900/01/01’
# ---------------------------------------------------------
df2["Date"] = df2["Date"].fillna("1900/01/01")
print("\nApós substituir Date nulos por '1900/01/01':")
print(df2)

# ---------------------------------------------------------
# 6) Tentar converter Date para datetime (vai dar erro)
# ---------------------------------------------------------
# df2["Date"] = pd.to_datetime(df2["Date"], format="%Y/%m/%d")

# ---------------------------------------------------------
# 7) Trocar 1900/01/01 por NaN
# ---------------------------------------------------------
df2["Date"] = df2["Date"].replace("1900/01/01", np.nan)

# Tentar converter novamente
df2["Date"] = pd.to_datetime(df2["Date"], format="%Y/%m/%d", errors="ignore")
print("\nApós tratar o 1900/01/01:")
print(df2)

# ---------------------------------------------------------
# 8) Tratar o valor “20201226” que está como string
# ---------------------------------------------------------
df2["Date"] = df2["Date"].replace("20201226", "2020/12/26")

# ---------------------------------------------------------
# 9) Agora, converter toda a coluna novamente
# ---------------------------------------------------------
df2["Date"] = pd.to_datetime(df2["Date"], errors="coerce")

print("\nApós converter toda a coluna Date:")
print(df2)

# ---------------------------------------------------------
# 10) Remover registros com valores nulos (apenas Date)
# ---------------------------------------------------------
df2 = df2.dropna(subset=["Date"])

print("\nDataFrame final, limpo:")
print(df2)