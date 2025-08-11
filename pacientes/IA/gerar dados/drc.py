# ///////////////////////////// DOENÇA RENAL CRÕNICA ///////////////////////

import pandas as pd
import numpy as np
from calcular_pontuacao import calcular_pontuacao_drc

# Tamanho do dataset
n = 500
np.random.seed(42)

# Gerar dados fictícios coerentes
data = {
    "idade": np.random.randint(20, 90, n),
    "sexo": np.random.choice(["M", "F"], n),
    "hipertensao": np.random.randint(0, 2, n),
    "pressao_sistolica": np.random.randint(90, 180, n),
    "pressao_diastolica": np.random.randint(60, 120, n),
    "diabetes": np.random.randint(0, 2, n),
    "glicose": np.round(np.random.uniform(70, 200, n), 1),
    "uso_de_medicamentos": np.random.randint(0, 2, n),
    "historico_familiar_renal": np.random.randint(0, 2, n),
    "tfge": np.round(np.random.uniform(30, 120, n), 1),
    "albuminuria": np.random.randint(0, 2, n),
    "creatinina": np.round(np.random.uniform(0.5, 5.0, n), 2),
    "ureia": np.round(np.random.uniform(10, 150, n), 1),
    "hemoglobina": np.round(np.random.uniform(8.0, 16.0,    n), 1),
    "potassio": np.round(np.random.uniform(3.0, 6.0, n), 1),
    "proteinuria": np.random.randint(0, 2, n),  # agora binário (0 = não, 1 = sim)
}

# Função para determinar possível DRC
def determinar_drc(row):
    score = calcular_pontuacao_drc(
        idade=row["idade"],
        sexo=row["sexo"],
        hipertensao=row["hipertensao"],
        pressao_sistolica=row["pressao_sistolica"],
        pressao_diastolica=row["pressao_diastolica"],
        diabetes=row["diabetes"],
        glicose=row["glicose"],
        uso_de_medicamentos=row["uso_de_medicamentos"],
        historico_familiar_renal=row["historico_familiar_renal"],
        tfge=row["tfge"],
        albuminuria=row["albuminuria"],
        creatinina=row["creatinina"],
        ureia=row["ureia"],
        hemoglobina=row["hemoglobina"],
        potassio=row["potassio"],
        proteinuria=row["proteinuria"],  
    )

    return 1 if score >= 60 else 0

# Criar DataFrame e aplicar a função
df = pd.DataFrame(data)
df["tem_drc"] = df.apply(determinar_drc, axis=1)

# Visualizar as primeiras linhas
print(df.head())

# Salvar se quiser
df.to_csv("IA/dados/dados_drc.csv", index=False)
