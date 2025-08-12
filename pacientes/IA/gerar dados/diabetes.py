# ///////////////////////////////// DIABETES ////////////////////////////////////////

import pandas as pd
import numpy as np
from calcular_pontuacao import calcular_pontuacao_diabetes

# Tamanho do dataset
n = 500
np.random.seed(42)

# Gerar dados fictícios coerentes
data = {
    "idade": np.random.randint(18, 90, n),
    "glicemia_em_jejum": np.round(np.clip(np.random.normal(100, 40, n), 60, 300), 1),
    "hbA1c": np.round(np.clip(np.random.normal(5.8, 1.5, n), 4.0, 12.0), 1),
    "ttgo": np.round(np.clip(np.random.normal(150, 40, n), 100, 300), 1),
    "imc": np.round(np.clip(np.random.normal(28, 5, n), 18.5, 45), 1),
    "atividade_fisica": np.random.choice([0, 1], n, p=[0.3, 0.7]),  # 30% sedentários
    "alcool": np.random.choice([0, 1], n, p=[0.2, 0.8]),  # 20% uso excessivo
    "historico_familiar_diabetes": np.random.choice([0, 1], n, p=[0.6, 0.4]),
}

# Derivar colunas baseadas nas outras (uso de medicamentos e sintomas)
data["uso_de_medicamentos_diabetes"] = [
    int(glicemia >= 140 or hbA1c >= 6.5)
    for glicemia, hbA1c in zip(data["glicemia_em_jejum"], data["hbA1c"])
]

data["sintomas_classicos_diabetes"] = [
    int(np.random.rand() < (0.7 if glicemia > 200 else 0.2))
    for glicemia in data["glicemia_em_jejum"]
]

# Função para determinar possível diabetes
def determinar_diabetes(row):
    score = calcular_pontuacao_diabetes(
        idade=row["idade"],
        glicemia_em_jejum=row["glicemia_em_jejum"],
        hbA1c=row["hbA1c"],
        ttgo=row["ttgo"],
        imc=row["imc"],
        atividade_fisica=row["atividade_fisica"],
        alcool=row["alcool"],
        historico_familiar_diabetes=row["historico_familiar_diabetes"],
        uso_de_medicamentos_diabetes=row["uso_de_medicamentos_diabetes"],
        sintomas_classicos_diabetes=row["sintomas_classicos_diabetes"],
    )
    return 1 if score >= 60 else 0

# Criar DataFrame e aplicar a função
df = pd.DataFrame(data)
df["tem_diabetes"] = df.apply(determinar_diabetes, axis=1)

# Visualizar as primeiras linhas
print(df.head())

# Salvar se quiser
df.to_csv("pacientes/IA/dados/dados_diabetes.csv", index=False)
