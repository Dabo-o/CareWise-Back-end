import joblib
from prever_pacientes import *


# Carregar modelos
modelos = {
    "Diabetes": joblib.load("pacientes/IA/modelos/modelo_diabetes.pkl"),
    "Hipertensão": joblib.load("pacientes/IA/modelos/modelo_hipertensao.pkl"),
    "Doença Renal Crônica (DRC)": joblib.load("pacientes/IA/modelos/modelo_drc.pkl"),
    "DPOC": joblib.load("pacientes/IA/modelos/modelo_dpoc.pkl"),
    "Asma": joblib.load("pacientes/IA/modelos/modelo_asma.pkl"),
    "Obesidade": joblib.load("pacientes/IA/modelos/modelo_obesidade.pkl"),
    "AIDS": joblib.load("pacientes/IA/modelos/modelo_aids.pkl"),
    "Óssea": joblib.load("pacientes/IA/modelos/modelo_ossea.pkl"),
    "Cardiovascular": joblib.load("pacientes/IA/modelos/modelo_cardiovascular.pkl"),
}

# Funções para gerar pacientes por doença
geradores = {
    "Diabetes": gerar_paciente_aleatorio_diabetes_df,
    "Hipertensão": gerar_paciente_aleatorio_hipertensao_df,
    "Doença Renal Crônica (DRC)": gerar_paciente_aleatorio_drc_df,
    "DPOC": gerar_paciente_aleatorio_dpoc_df,
    "Asma": gerar_paciente_aleatorio_asma_df,
    "AIDS": gerar_paciente_aleatorio_aids_df,
    "Obesidade": gerar_paciente_aleatorio_obesidade_df,
    "Óssea": gerar_paciente_aleatorio_ossea_df,
    "Cardiovascular": gerar_paciente_aleatorio_cardiovascular_df,
}

for i in range(1, 2):
    print("\n============== Diagnóstico ==============")
    print(f"Paciente {i}:")

    for nome_doenca, modelo in modelos.items():
        gerador = geradores[nome_doenca]
        entrada = gerador()
        probabilidade = modelo.predict_proba(entrada)[0][1]
        print(f" - Probabilidade de {nome_doenca}: {probabilidade * 100:.2f}%")

    print("=========================================\n")