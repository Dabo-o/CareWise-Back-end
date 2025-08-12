# ////////////////////////////////////////// DOENÇA ÓSSEA ///////////////////////////////////

import numpy as np
import pandas as pd
from calcular_pontuacao import calcular_pontuacao_osteoporose

np.random.seed(42)

n = 500  # número de registros

ossea_data = {
    'idade': np.random.randint(30, 90, n),
    'sexo': np.random.randint(0, 2, n),  # 0 = feminino, 1 = masculino
    'atividade_fisica': np.random.randint(0, 2, n),
    'baixo_peso': np.random.randint(0, 2, n),
    'deficiencia_calcio': np.random.randint(0, 2, n),
    'deficiencia_vitamina_d': np.random.randint(0, 2, n),
    'historico_familiar_osseo': np.random.randint(0, 2, n),
    'fumante': np.random.randint(0, 2, n),
    'alcool': np.random.randint(0, 2, n),
    'doencas_autoimunes': np.random.randint(0, 2, n),
    'uso_corticoides': np.random.randint(0, 2, n),
}

# Lógica para definir se tem doença óssea
def determinar_doenca_ossea(row):
    score = calcular_pontuacao_osteoporose(
    idade=row['idade'],
    sexo=row['sexo'],
    atividade_fisica=row['atividade_fisica'],
    baixo_peso=row['baixo_peso'],
    deficiencia_calcio=row['deficiencia_calcio'],
    deficiencia_vitamina_d=row['deficiencia_vitamina_d'],
    historico_familiar_osseo=row['historico_familiar_osseo'],
    fumante=row['fumante'],
    alcool=row['alcool'],
    doencas_autoimunes=row['doencas_autoimunes'],
    uso_corticoides=row['uso_corticoides'], 
    )

    return 1 if score >= 70 else 0

df = pd.DataFrame(ossea_data)
df["tem_doenca_ossea"] = df.apply(determinar_doenca_ossea, axis=1)

print(df.head())

# Salvar dataset
df.to_csv("pacientes/IA/dados/dados_ossea.csv", index=False)
