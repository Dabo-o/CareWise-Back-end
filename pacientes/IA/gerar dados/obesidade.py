# ////////////////////////////////////////// OBESIDADE ///////////////////////////////////

import numpy as np
import pandas as pd
from calcular_pontuacao import calcular_pontuacao_obesidade

np.random.seed(42)  # Para reprodutibilidade

n = 500  # número de registros

obesidade_data = {
    'idade': np.random.randint(18, 80, n),
    'sexo': np.random.choice(['masculino', 'feminino'], n),
    'altura_m': np.random.normal(1.65, 0.1, n).round(2),  # média de altura em metros
    'peso_kg': np.random.normal(80, 20, n).round(1),  # média de peso em kg
    'atividade_fisica': np.random.randint(0, 2, n),  # 0 = sedentário, 1 = ativo
    'alimentacao_ruim': np.random.randint(0, 2, n),  # 0 = saudável, 1 = ruim
    'historico_familiar_obesidade': np.random.randint(0, 2, n),  # 0 = não, 1 = sim
    'disturbio_metabolico': np.random.randint(0, 2, n),  # 0 = não, 1 = sim
}

# Função para calcular IMC
def calcular_imc(row):
    return round(row['peso_kg'] / (row['altura_m'] ** 2), 1)

# Função para determinar obesidade
def determinar_obesidade(row):
    imc = calcular_imc(row)
    score = calcular_pontuacao_obesidade(
        imc=imc,
        atividade_fisica=row['atividade_fisica'], 
        alimentacao_ruim=row['alimentacao_ruim'], 
        historico_familiar_obesidade=row['historico_familiar_obesidade'],  
        disturbio_metabolico=row['disturbio_metabolico'],  
    )
    return 1 if score >= 70 else 0

# Criar DataFrame e aplicar funções
df = pd.DataFrame(obesidade_data)
df["imc"] = df.apply(calcular_imc, axis=1)
df["tem_obesidade"] = df.apply(determinar_obesidade, axis=1)

# Visualizar os primeiros dados
print(df.head())

# Salvar se quiser
df.to_csv("pacientes/IA/dados/dados_obesidade.csv", index=False)