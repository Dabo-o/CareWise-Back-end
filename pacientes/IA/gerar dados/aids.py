# ////////////////////////////////////////// HIV / AIDS ///////////////////////////////////

import numpy as np
import pandas as pd
from calcular_pontuacao import calcular_pontuacao_hiv

np.random.seed(42)  # Para reprodutibilidade

n = 200  # número de registros

aids_data = {
    'idade': np.random.randint(18, 70, n),
    'parceiros_sexuais': np.random.randint(0, 10, n),  # número de parceiros sexuais no último ano
    'uso_preservativo': np.random.randint(0, 2, n),  # 0 = não usa, 1 = usa
    'relacao_sexual_sem_protecao': np.random.randint(0, 2, n),  # 0 = não, 1 = sim
    'drogas_injetaveis': np.random.randint(0, 2, n),  # 0 = não, 1 = sim
    'transfusao_sanguinea': np.random.randint(0, 2, n),  # 0 = não, 1 = sim
    'relacao_com_pessoa_hiv': np.random.randint(0, 2, n),  # contato íntimo com pessoa HIV+
    'sintomas_iniciais': np.random.randint(0, 2, n),  # febre, perda de peso, linfonodos, etc.
    'quantidade_celulas_por_milimetro_cubico': np.random.randint(0, 800, n)
}

# Lógica simples para marcar presença de AIDS
def determinar_aids(row):
    score = calcular_pontuacao_hiv(
        parceiros_sexuais=row['parceiros_sexuais'],
        uso_preservativo=row['uso_preservativo'],
        relacao_sexual_sem_protecao=row['relacao_sexual_sem_protecao'],
        drogas_injetaveis=row['drogas_injetaveis'],
        transfusao_sanguinea=row['transfusao_sanguinea'],
        relacao_com_pessoa_hiv=row['relacao_com_pessoa_hiv'],
        sintomas_iniciais=row['sintomas_iniciais'],
        quantidade_celulas_por_milimetro_cubico=row['quantidade_celulas_por_milimetro_cubico']
    )
    
    # Limiares mais realistas baseados na pontuação
    if score >= 70:
        return 1  # AIDS confirmada (imunodeficiência grave)
    else:
        return 0  # Baixo risco/Negativo

# Criar DataFrame e aplicar função
df = pd.DataFrame(aids_data)
df["tem_aids"] = df.apply(determinar_aids, axis=1)

# Visualizar os primeiros dados
print(df.head())

# Salvar em CSV
df.to_csv("pacientes/IA/dados/dados_aids.csv", index=False)