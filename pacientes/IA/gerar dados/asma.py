#  //////////////////////////////////// ASMA ////////////////////////////////////////////

import numpy as np
import pandas as pd
from calcular_pontuacao import calcular_pontuacao_asma

np.random.seed(42)  # Reprodutibilidade

n = 500

asma_data = {
    'idade': np.random.randint(5, 70, n),
    'exposicao_alergenos': np.random.randint(0, 2, n),  # 0 = não, 1 = sim
    'fumante_passivo': np.random.randint(0, 2, n),  # 0 = não, 1 = sim
    'infeccoes_respiratorias_frequentes': np.random.randint(0, 2, n),
    'historico_familiar_asma': np.random.randint(0, 2, n),
    'dispneia': np.random.randint(0, 2, n),  # Falta de ar
    'sibilancia': np.random.randint(0, 2, n),  # Chiado no peito
    'tosse': np.random.randint(0, 2, n),
    'obstrucao_vias_respiratorias': np.random.randint(0, 2, n),
}

# Lógica para determinar se tem Asma
def determinar_asma(row):
    score = calcular_pontuacao_asma(
        idade=row['idade'] ,
        exposicao_alergenos=row['exposicao_alergenos'],
        fumante_passivo=row['fumante_passivo'] , 
        infeccoes_respiratorias_frequentes=row['infeccoes_respiratorias_frequentes'],
        historico_familiar_asma=row['historico_familiar_asma'],
        dispneia=row['dispneia'] , 
        sibilancia=row['sibilancia'],  
        tosse=row['tosse'] ,
        obstrucao_vias_respiratorias=row['obstrucao_vias_respiratorias']
    )

    return 1 if score >= 70 else 0
   


# Criar DataFrame e aplicar diagnóstico
df = pd.DataFrame(asma_data)
df["tem_asma"] = df.apply(determinar_asma, axis=1)

# Exibir as primeiras linhas
print(df.head())

# Salvar
df.to_csv("pacientes/IA/dados/dados_asma.csv", index=False)