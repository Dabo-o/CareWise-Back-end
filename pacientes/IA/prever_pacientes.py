import numpy as np
import pandas as pd


def gerar_paciente_aleatorio_diabetes_df():
    colunas = [
        "idade",
        "glicemia_em_jejum",
        "hbA1c",
        "ttgo",
        "imc",
        "atividade_fisica",
        "alcool",
        "historico_familiar_diabetes",
        "uso_de_medicamentos_diabetes",
        "sintomas_classicos_diabetes",
    ]

    # Geração com distribuições realistas
    idade = int(np.clip(np.random.normal(55, 15), 18, 90))
    glicemia_em_jejum = np.round(np.clip(np.random.normal(100, 40), 60, 300), 1)
    hbA1c = np.round(np.clip(np.random.normal(5.8, 1.5), 4.0, 12.0), 1)
    ttgo = np.round(np.clip(np.random.normal(150, 40), 100, 300), 1)
    imc = np.round(np.clip(np.random.normal(28, 5), 18.5, 45), 1)

    # Probabilidade de sedentarismo: 30%
    atividade_fisica = int(np.random.rand() < 0.3)

    # Probabilidade de uso excessivo de álcool: 20%
    alcool = int(np.random.rand() < 0.2)

    # Histórico familiar em 40% dos casos
    historico_familiar_diabetes = int(np.random.rand() < 0.4)

    # Uso de medicamentos apenas se glicemia ou HbA1c estiverem elevadas
    uso_de_medicamentos_diabetes = int(glicemia_em_jejum >= 140 or hbA1c >= 6.5)

    # Sintomas mais prováveis se glicemia for muito alta
    sintomas_prob = 0.7 if glicemia_em_jejum > 200 else 0.2
    sintomas_classicos_diabetes = int(np.random.rand() < sintomas_prob)

    dados = {
        "idade": [idade],
        "glicemia_em_jejum": [glicemia_em_jejum],
        "hbA1c": [hbA1c],
        "ttgo": [ttgo],
        "imc": [imc],
        "atividade_fisica": [atividade_fisica],
        "alcool": [alcool],
        "historico_familiar_diabetes": [historico_familiar_diabetes],
        "uso_de_medicamentos_diabetes": [uso_de_medicamentos_diabetes],
        "sintomas_classicos_diabetes": [sintomas_classicos_diabetes],
    }

    return pd.DataFrame(dados, columns=colunas)

def gerar_paciente_aleatorio_hipertensao_df():
    colunas = [
        "idade",
        "pas",
        "pad",
        "imc",
        "atividade_fisica",
        "alcool",
        "fumante",
        "historico_familiar_hipertensao",
        "uso_de_medicamentos_hipertensao",
    ]

    # Geração de dados realistas
    idade = int(np.clip(np.random.normal(55, 15), 20, 90))

    # PAS e PAD baseados em distribuição normal, mas com influência de fatores de risco
    base_pas = np.random.normal(120, 15)
    base_pad = np.random.normal(80, 10)

    # IMC (média um pouco elevada)
    imc = np.round(np.clip(np.random.normal(28, 5), 18.5, 45), 1)

    # Probabilidade de fatores de risco
    atividade_fisica = int(np.random.rand() < 0.3)  # 30% sedentários
    alcool = int(np.random.rand() < 0.25)           # 25% consumo frequente
    fumante = int(np.random.rand() < 0.2)           # 20% fumantes
    historico_familiar = int(np.random.rand() < 0.4)  # 40% com histórico familiar

    # Se vários fatores de risco estiverem presentes, aumenta PAS/PAD
    risco_total = (
        10 * atividade_fisica +
        10 * alcool +
        15 * fumante +
        10 * (imc > 30) +
        10 * (idade > 60) +
        10 * historico_familiar
    )

    pas = np.round(np.clip(base_pas + risco_total * 0.5, 100, 200), 1)
    pad = np.round(np.clip(base_pad + risco_total * 0.4, 60, 120), 1)

    # Uso de medicamentos se PAS ≥ 140 ou PAD ≥ 90
    uso_medicamentos = int(pas >= 140 or pad >= 90)

    dados = {
        "idade": [idade],
        "pas": [pas],
        "pad": [pad],
        "imc": [imc],
        "atividade_fisica": [atividade_fisica],
        "alcool": [alcool],
        "fumante": [fumante],
        "historico_familiar_hipertensao": [historico_familiar],
        "uso_de_medicamentos_hipertensao": [uso_medicamentos],
    }

    return pd.DataFrame(dados, columns=colunas)

def gerar_paciente_aleatorio_drc_df():
    colunas = [
        "idade",
        "sexo",
        "hipertensao",
        "pressao_sistolica",
        "pressao_diastolica",
        "diabetes",
        "glicose",
        "uso_de_medicamentos",
        "historico_familiar_renal",
        "tfge",
        "albuminuria",
        "creatinina",
        "ureia",
        "hemoglobina",
        "potassio",
        "proteinuria",
    ]

    idade = int(np.clip(np.random.normal(60, 15), 20, 90))
    sexo = int(np.random.randint(0, 2))  # 0 = feminino, 1 = masculino

    hipertensao = int(np.random.rand() < 0.4)  # prevalente em DRC
    diabetes = int(np.random.rand() < 0.3)     # comum também

    uso_medicamentos = int(np.random.rand() < 0.5)
    historico_familiar = int(np.random.rand() < 0.3)

    # Pressão com influência de hipertensão
    pressao_sistolica = np.round(np.clip(np.random.normal(140 if hipertensao else 120, 15), 90, 200), 1)
    pressao_diastolica = np.round(np.clip(np.random.normal(90 if hipertensao else 75, 10), 60, 120), 1)

    # Glicose mais alta se tem diabetes
    glicose = np.round(np.random.normal(160 if diabetes else 90, 30), 1)

    # Função renal (TFG e creatinina)
    tfge = np.round(np.clip(np.random.normal(60, 30), 5, 120), 1)
    creatinina = np.round(np.clip(np.random.normal(1.5 if tfge < 60 else 1.0, 0.5), 0.4, 15), 1)

    # Albuminúria e proteinúria são mais prováveis com DRC
    albuminuria = int(np.random.rand() < (0.6 if tfge < 60 else 0.2))
    proteinuria = int(np.random.rand() < (0.5 if tfge < 60 else 0.2))

    # Outros parâmetros
    ureia = np.round(np.clip(np.random.normal(50 if tfge < 60 else 30, 15), 10, 200), 2)
    hemoglobina = np.round(np.clip(np.random.normal(11.5 if tfge < 60 else 13.5, 1.5), 8, 18), 1)
    potassio = np.round(np.clip(np.random.normal(5.0 if tfge < 60 else 4.2, 0.5), 2.5, 7.0), 1)

    dados = {
        "idade": [idade],
        "sexo": [sexo],
        "hipertensao": [hipertensao],
        "pressao_sistolica": [pressao_sistolica],
        "pressao_diastolica": [pressao_diastolica],
        "diabetes": [diabetes],
        "glicose": [glicose],
        "uso_de_medicamentos": [uso_medicamentos],
        "historico_familiar_renal": [historico_familiar],
        "tfge": [tfge],
        "albuminuria": [albuminuria],
        "creatinina": [creatinina],
        "ureia": [ureia],
        "hemoglobina": [hemoglobina],
        "potassio": [potassio],
        "proteinuria": [proteinuria],
    }

    return pd.DataFrame(dados, columns=colunas)


def gerar_paciente_aleatorio_dpoc_df():
    colunas = [
        "idade",
        "fumante",
        "ex_fumante",
        "exposicao_a_poluentes",
        "tosse",
        "falta_de_ar",
        "sibilancia",
        "capacidade_pulmonar",
        "atividade_fisica",
    ]

    idade = int(np.clip(np.random.normal(65, 10), 40, 90))

    # DPOC é fortemente associada a tabagismo e poluentes
    fumante = int(np.random.rand() < 0.3)
    ex_fumante = int(np.random.rand() < 0.5 if not fumante else 0)
    exposicao_poluentes = int(np.random.rand() < 0.4)

    # Sintomas são mais prováveis se fumante ou exposto a poluentes
    risco_sintomas = fumante or ex_fumante or exposicao_poluentes

    tosse = int(np.random.rand() < (0.6 if risco_sintomas else 0.2))
    falta_de_ar = int(np.random.rand() < (0.5 if risco_sintomas else 0.2))
    sibilancia = int(np.random.rand() < (0.4 if risco_sintomas else 0.1))

    # Capacidade pulmonar reduzida em casos com sintomas
    capacidade_pulmonar = np.round(
        np.clip(np.random.normal(65 if risco_sintomas else 80, 10), 30, 100), 1
    )

    # Atividade física tende a ser menor se há sintomas respiratórios
    atividade_fisica = int(np.random.rand() < (0.3 if falta_de_ar else 0.6))

    dados = {
        "idade": [idade],
        "fumante": [fumante],
        "ex_fumante": [ex_fumante],
        "exposicao_a_poluentes": [exposicao_poluentes],
        "tosse": [tosse],
        "falta_de_ar": [falta_de_ar],
        "sibilancia": [sibilancia],
        "capacidade_pulmonar": [capacidade_pulmonar],
        "atividade_fisica": [atividade_fisica],
    }

    return pd.DataFrame(dados, columns=colunas)


def gerar_paciente_aleatorio_asma_df():
    colunas = [
        "idade",
        "exposicao_alergenos",
        "fumante_passivo",
        "infeccoes_respiratorias_frequentes",
        "historico_familiar_asma",
        "dispneia",
        "sibilancia",
        "tosse",
        "obstrucao_vias_respiratorias",
    ]

    idade = int(np.clip(np.random.normal(20, 15), 5, 70))

    exposicao_alergenos = int(np.random.rand() < 0.4)
    fumante_passivo = int(np.random.rand() < 0.3)
    infeccoes_frequentes = int(np.random.rand() < (0.4 if idade < 12 else 0.2))
    historico_familiar = int(np.random.rand() < 0.5)

    # Probabilidade aumentada se houver fatores de risco
    risco = (
        exposicao_alergenos
        + fumante_passivo
        + infeccoes_frequentes
        + historico_familiar
    ) >= 2

    dispneia = int(np.random.rand() < (0.5 if risco else 0.2))
    sibilancia = int(np.random.rand() < (0.5 if risco else 0.2))
    tosse = int(np.random.rand() < (0.6 if risco else 0.3))
    obstrucao_vias = int(np.random.rand() < (0.5 if risco else 0.2))

    dados = {
        "idade": [idade],
        "exposicao_alergenos": [exposicao_alergenos],
        "fumante_passivo": [fumante_passivo],
        "infeccoes_respiratorias_frequentes": [infeccoes_frequentes],
        "historico_familiar_asma": [historico_familiar],
        "dispneia": [dispneia],
        "sibilancia": [sibilancia],
        "tosse": [tosse],
        "obstrucao_vias_respiratorias": [obstrucao_vias],
    }

    return pd.DataFrame(dados, columns=colunas)


def gerar_paciente_aleatorio_aids_df():
    colunas = [
        "idade",
        "parceiros_sexuais",
        "uso_preservativo",
        "relacao_sexual_sem_protecao",
        "drogas_injetaveis",
        "transfusao_sanguinea",
        "relacao_com_pessoa_hiv",
        "sintomas_iniciais",
        "quantidade_celulas_por_milimetro_cubico",
    ]
    dados = {
        "idade": [np.random.randint(18, 70)],
        "parceiros_sexuais": [np.random.randint(0, 10)],
        "uso_preservativo": [np.random.randint(0, 2)],
        "relacao_sexual_sem_protecao": [np.random.randint(0, 2)],
        "drogas_injetaveis": [np.random.randint(0, 2)],
        "transfusao_sanguinea": [np.random.randint(0, 2)],
        "relacao_com_pessoa_hiv": [np.random.randint(0, 2)],
        "sintomas_iniciais": [np.random.randint(0, 2)],
        "quantidade_celulas_por_milimetro_cubico": [np.random.randint(0, 800)]
    }
    return pd.DataFrame(dados, columns=colunas)

def gerar_paciente_aleatorio_obesidade_df():
    colunas = [
        "idade",
        "sexo",
        "altura_m",
        "peso_kg",
        "atividade_fisica",
        "alimentacao_ruim",
        "historico_familiar_obesidade",
        "disturbio_metabolico",
        "imc",
    ]
    altura = np.round(np.random.normal(1.65, 0.1), 2)
    peso = np.round(np.random.normal(80, 20), 1)
    imc = np.round(peso / (altura ** 2), 1)
    dados = {
        "idade": [np.random.randint(18, 80)],
        "sexo": [np.random.randint(0, 2)],
        "altura_m": [altura],
        "peso_kg": [peso],
        "atividade_fisica": [np.random.randint(0, 2)],
        "alimentacao_ruim": [np.random.randint(0, 2)],
        "historico_familiar_obesidade": [np.random.randint(0, 2)],
        "disturbio_metabolico": [np.random.randint(0, 2)],
        "imc": [imc],
    }
    return pd.DataFrame(dados, columns=colunas)

def gerar_paciente_aleatorio_ossea_df():
    colunas = [
        "idade",
        "sexo",
        "atividade_fisica",
        "baixo_peso",
        "deficiencia_calcio",
        "deficiencia_vitamina_d",
        "historico_familiar_osseo",
        "fumante",
        "alcool",
        "doencas_autoimunes",
        "uso_corticoides",
    ]
    dados = {
        "idade": [np.random.randint(30, 90)],
        "sexo": [np.random.randint(0, 2)],
        "atividade_fisica": [np.random.randint(0, 2)],
        "baixo_peso": [np.random.randint(0, 2)],
        "deficiencia_calcio": [np.random.randint(0, 2)],
        "deficiencia_vitamina_d": [np.random.randint(0, 2)],
        "historico_familiar_osseo": [np.random.randint(0, 2)],
        "fumante": [np.random.randint(0, 2)],
        "alcool": [np.random.randint(0, 2)],
        "doencas_autoimunes": [np.random.randint(0, 2)],
        "uso_corticoides": [np.random.randint(0, 2)],
    }
    return pd.DataFrame(dados, columns=colunas)

def gerar_paciente_aleatorio_cardiovascular_df():
    colunas = [
        "idade",
        "sexo",
        "fumante",
        "obeso",
        "colesterol_alto",
        "hipertensao",
        "diabetes",
        "atividade_fisica",
        "historico_familiar_cardiovascular",
        "pressao_sistolica",
        "colesterol_total",
    ]
    dados = {
        "idade": [np.random.randint(18, 90)],
        "sexo": [np.random.randint(0, 2)],
        "fumante": [np.random.randint(0, 2)],
        "obeso": [np.random.randint(0, 2)],
        "colesterol_alto": [np.random.randint(0, 2)],
        "hipertensao": [np.random.randint(0, 2)],
        "diabetes": [np.random.randint(0, 2)],
        "atividade_fisica": [np.random.randint(0, 2)],
        "historico_familiar_cardiovascular": [np.random.randint(0, 2)],
        "pressao_sistolica": [round(np.random.uniform(110, 180), 1)],
        "colesterol_total": [round(np.random.uniform(150, 300), 1)],
    }
    return pd.DataFrame(dados, columns=colunas)



# Lista de doenças e funções correspondentes
pacientes = {
    "Diabetes": gerar_paciente_aleatorio_diabetes_df,
    "Hipertensão": gerar_paciente_aleatorio_hipertensao_df,
    "DRC": gerar_paciente_aleatorio_drc_df,
    "DPOC": gerar_paciente_aleatorio_dpoc_df,
    "Asma": gerar_paciente_aleatorio_asma_df,
    "AIDS": gerar_paciente_aleatorio_aids_df,
    "Obesidade": gerar_paciente_aleatorio_obesidade_df,
    "Óssea": gerar_paciente_aleatorio_ossea_df,
    "Cardiovascular": gerar_paciente_aleatorio_cardiovascular_df,
}

for nome, func in pacientes.items():
    print(f"\nPaciente Aleatório - {nome}:")
    print(func().iloc[0])