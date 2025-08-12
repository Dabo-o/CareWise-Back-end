# //////////////////////////////////////// HIPERTENSÃO //////////////////////////////////////////

import numpy as np
import pandas as pd
from calcular_pontuacao import calcular_pontuacao_hipertensao

np.random.seed(42)

n = 500

# Gera 70% pacientes normais e 30% hipertensos (com pressão elevada)
pas = np.concatenate([
    np.random.normal(125, 10, int(n * 0.7)),  # normais
    np.random.normal(150, 10, int(n * 0.3))   # hipertensos
])

pad = np.concatenate([
    np.random.normal(80, 8, int(n * 0.7)),
    np.random.normal(95, 8, int(n * 0.3))
])

# Idade: mais idosos nos hipertensos
idade = np.concatenate([
    np.random.randint(20, 60, int(n * 0.7)),
    np.random.randint(60, 80, int(n * 0.3))
])

hipertensao_data = {
    'idade': idade,
    'pas': pas.round(1),
    'pad': pad.round(1),
    'imc': np.round(np.random.normal(29, 5, n), 1),  # levemente acima do peso
    'atividade_fisica': np.random.randint(0, 2, n),
    'alcool': np.random.randint(0, 2, n),
    'fumante': np.random.randint(0, 2, n),
    'historico_familiar_hipertensao': np.random.randint(0, 2, n),
    'uso_de_medicamentos_hipertensao': np.random.randint(0, 2, n),
}


# Lógica simples para marcar presença de Hipertensão
# Exemplo para hipertensão
def determinar_hipertensao(row):
    score = calcular_pontuacao_hipertensao(
        idade=row['idade'],
        pas=row['pas'],
        pad=row['pad'],
        imc=row['imc'],
        atividade_fisica=row['atividade_fisica'],
        alcool=row['alcool'],
        fumante=row['fumante'],
        historico_familiar_hipertensao=row['historico_familiar_hipertensao'],
        uso_de_medicamentos_hipertensao=row['uso_de_medicamentos_hipertensao'],   
    )

    return 1 if score >= 55 else 0


df = pd.DataFrame(hipertensao_data)
df["tem_hipertensao"] = df.apply(determinar_hipertensao, axis=1)

# Visualizar as primeiras linhas
print(df.head())

# Salvar se quiser
df.to_csv("pacientes/IA/dados/dados_hipertensao.csv", index=False)
