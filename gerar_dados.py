# gerar_dados.py
# Esse script cria um arquivo CSV com dados fictícios de inspeções agroalimentares.
# Em projetos reais, esses dados viriam de um banco de dados ou sistema da empresa.

import pandas as pd
import random
from datetime import datetime, timedelta

produtos = ["Frango", "Soja", "Milho", "Carne Bovina", "Leite", "Ovos"]
fornecedores = ["AgroNorte", "FazendaSul", "CampoVerde", "TerraFértil", "AgroLeste"]
inspetores = ["Carlos Silva", "Ana Lima", "Pedro Souza", "Julia Mendes"]
resultados = ["Aprovado", "Aprovado", "Aprovado", "Reprovado", "Aprovado com Ressalvas"]
#   "Aprovado" aparece 3x para ser um resultado mais comum e real


#   Gerando as 200 linhas de dados

random.seed(42)

data_inicio = datetime(2024, 1, 1)

registros = []  

for i in range(1, 201):
    data = data_inicio + timedelta(days=random.randint(0, 364))
    produto = random.choice(produtos)
    fornecedor = random.choice(fornecedores)
    resultado = random.choice(resultados)
    inspetor = random.choice(inspetores)
    temperatura = round(random.uniform(2.0, 10.0), 1)
    ph = round(random.uniform(4.5, 7.5), 2)
    lote = f"LOTE-{random.randint(1000, 9999)}"

    registros.append({
        "id_inspecao": i,
        "data": data.strftime("%Y-%m-%d"),
        "produto": produto,
        "fornecedor": fornecedor,
        "lote": lote,
        "inspetor": inspetor,
        "temperatura_c": temperatura,
        "ph": ph,
        "resultado": resultado
    })

df = pd.DataFrame(registros)
df.to_csv("inspecoes.csv", index=False)

print(f"✅ Arquivo 'inspecoes.csv' criado com 200 registros!")
print(df.head())
