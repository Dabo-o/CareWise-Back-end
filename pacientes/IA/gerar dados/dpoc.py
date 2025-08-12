# ////////////////////////////////////////// DOENÇA PULMONAR OBSTRUTIVA CRONICA ///////////////////////////////////

import numpy as np
import pandas as pd
from calcular_pontuacao import calcular_pontuacao_pulmonar

np.random.seed(42)  # Para reprodutibilidade

n = 500  # número de registros

dpoc_data = {
    'idade': np.random.randint(40, 90, n),
    'fumante': np.random.randint(0, 2, n),  # 0 = não, 1 = sim
    'ex_fumante': np.random.randint(0, 2, n),  # 0 = não, 1 = sim
    'exposicao_a_poluentes': np.random.randint(0, 2, n),  # 0 = não, 1 = sim
    'tosse': np.random.randint(0, 2, n),  # 0 = não, 1 = sim
    'falta_de_ar': np.random.randint(0, 2, n),  # 0 = não, 1 = sim
    'sibilancia': np.random.randint(0, 2, n),  # chiado no peito
    'capacidade_pulmonar': np.random.normal(80, 15, n).round(1),  # em % do previsto
    'atividade_fisica': np.random.randint(0, 2, n),  # 0 = sedentário, 1 = ativo
}

# Lógica simples para marcar presença de DPOC
def determinar_dpoc(row):
    score = calcular_pontuacao_pulmonar(
    idade=row['idade'],
    fumante=row['fumante'], 
    ex_fumante=row['ex_fumante'], 
    exposicao_a_poluentes=row['exposicao_a_poluentes'],  
    tosse=row['tosse'], 
    falta_de_ar=row['falta_de_ar'],  
    sibilancia=row['sibilancia'], 
    capacidade_pulmonar=row['capacidade_pulmonar'], 
    atividade_fisica=row['atividade_fisica'],  
    )

    return 1 if score >= 58 else 0

# Criar DataFrame e aplicar função
df = pd.DataFrame(dpoc_data)
df["tem_dpoc"] = df.apply(determinar_dpoc, axis=1)

# Visualizar os primeiros dados
print(df.head())

# Salvar se quiser
df.to_csv("pacientes/IA/dados/dados_dpoc.csv", index=False)