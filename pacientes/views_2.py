import os
import joblib
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Paciente
import numpy as np

BASE_MODELOS = os.path.join(os.path.dirname(__file__), 'IA', 'modelos')

MODELOS_INFO = {
    "Diabetes": {
        "arquivo": "modelo_diabetes.pkl",
        "features": ["idade","glicemia_em_jejum","hbA1c", "ttgo", "imc", "atividade_fisica", "alcool", "historico_familiar_diabetes", "uso_de_medicamentos_diabetes", "sintomas_classicos_diabetes"]
    },
    "Hipertensão": {
        "arquivo": "modelo_hipertensao.pkl",
        "features": ["idade", "pas", "pad", "imc", "atividade_fisica", "alcool", "fumante", "historico_familiar_hipertensao", "uso_de_medicamentos_hipertensao"]
    },
    "Asma": {
        "arquivo": "modelo_asma.pkl",
        "features": ["idade", "exposicao_alergenos", "fumante_passivo", "tosse", "sibilancia", "obstrucao_vias_respiratorias", "dispneia", "infeccoes_respiratorias_frequentes", "historico_familiar_asma"]
    },
    "Óssea": {
        "arquivo": "modelo_ossea.pkl",
        "features": ["idade", "sexo", "atividade_fisica", "baixo_peso", "deficiencia_calcio", "deficiencia_vitamina_d", "historico_familiar_osseo", "fumante", "alcool", "doencas_autoimunes", "uso_corticoides"]
    },
    "Aids": {
        "arquivo": "modelo_aids.pkl",
        "features": ["idade", "parceiros_sexuais", "uso_preservativo", "relacao_sexual_sem_protecao", "drogas_injetaveis", "transfusao_sanguinea", "relacao_com_pessoa_hiv", "sintomas_iniciais", "quantidade_celulas_por_milimetro_cubico"]
    },
    "Obesidade": {
        "arquivo": "modelo_obesidade.pkl",
        "features": ["idade", "sexo", "altura_m", "peso_kg", "atividade_fisica", "alimentacao_ruim", "historico_familiar_obesidade", "disturbio_metabolico", "imc"]
    },
    "Doença Pulmonar Obstrutiva Crônica (DPOC)": {
        "arquivo": "modelo_dpoc.pkl",
        "features": ["idade", "fumante", "ex_fumante", "exposicao_a_poluentes", "tosse", "falta_de_ar", "sibilancia", "capacidade_pulmonar", "atividade_fisica"]
    },
    "Doença Renal Crônica (DRC)": {
        "arquivo": "modelo_drc.pkl",
        "features": ["idade", "sexo", "hipertensao", "pas", "pad", "diabetes", "glicose", "uso_de_medicamentos", "historico_familiar_renal", "tfge", "albuminuria", "creatinina", "ureia", "hemoglobina", "potassio", "proteinuria"]
    },
    "Cardiovascular": {
        "arquivo": "modelo_cardiovascular.pkl",
        "features": ["idade", "sexo", "fumante", "obeso", "colesterol_alto", "hipertensao", "diabetes", "atividade_fisica", "historico_familiar_cardiovascular", "pas", "colesterol_total"]
    },
}

# Carrega modelos com tratamento de erro (lazy se preferir)
MODELOS_CARREGADOS = {}
for nome, info in MODELOS_INFO.items():
    caminho = os.path.join(BASE_MODELOS, info["arquivo"])
    try:
        MODELOS_CARREGADOS[nome] = joblib.load(caminho)
    except Exception as e:
        MODELOS_CARREGADOS[nome] = None
        print(f"[WARN] Não foi possível carregar {nome}: {caminho} -> {e}")

def _safe_cast(val):
    """Tenta converter para float; se não for possível retorna np.nan (imputável)."""
    try:
        if val is None:
            return np.nan
        return float(val)
    except Exception:
        return np.nan

@api_view(["POST"])
def prever_todas_doencas(request):

    id_paciente = request.data.get("id_paciente")
    if not id_paciente:
        return Response({"erro": "ID do paciente não fornecido"}, status=400)

    try:
        paciente = Paciente.objects.get(id=id_paciente)
    except Paciente.DoesNotExist:
        return Response({"erro": "Paciente não encontrado"}, status=404)
    
    # Dados fixos do paciente (converta para dict se necessário)
    dados_paciente = {
        "idade": paciente.idade,
        "sexo": paciente.sexo,
        "fumante": paciente.fumante,
        "atividade_fisica": paciente.atividade_fisica,
        "imc": paciente.imc,
        "alcool": paciente.alcool,
        "altura_m": paciente.altura_m,
        "peso_kg": paciente.peso_kg,

        "historico_familiar_diabetes": paciente.historico_familiar_diabetes,
        "historico_familiar_hipertensao": paciente.historico_familiar_hipertensao,
        "historico_familiar_asma": paciente.historico_familiar_asma,
        "historico_familiar_osseo": paciente.historico_familiar_osseo,
        "historico_familiar_obesidade": paciente.historico_familiar_obesidade,
        "historico_familiar_renal": paciente.historico_familiar_renal,
        "historico_familiar_cardiovascular": paciente.historico_familiar_cardiovascular,

        "obeso": paciente.obeso,
        "diabetes": paciente.diabetes,

    }

    dados_requisicao = request.data

    dados = {**dados_paciente, **dados_requisicao}

    resultados = {}
    mensagens_log = []

    for doenca, info in MODELOS_INFO.items():
        modelo = MODELOS_CARREGADOS.get(doenca)
        features = info["features"]

        # Se modelo não carregado, registra erro e segue
        if modelo is None:
            resultados[doenca] = "model_not_loaded"
            mensagens_log.append(f"{doenca}: modelo ausente")
            continue

        # Monta entrada convertendo valores (usar np.nan quando ausente)
        entrada_raw = [dados.get(f, None) for f in features]
        entrada_preparada = [[_safe_cast(v) for v in entrada_raw]]  # 1xN numpy-compatível

        # Fazer a predição com captura de erro (cada modelo isolado)
        try:
            proba = modelo.predict_proba(entrada_preparada)[0][1] * 100
            resultados[doenca] = f"{round(proba, 2)}%"
            mensagens_log.append(f"{doenca}: {resultados[doenca]}")
        except Exception as e:
            resultados[doenca] = "prediction_error"
            mensagens_log.append(f"{doenca}: erro na predição -> {e}")

    # imprime no servidor (útil para debug)
    print("\n===== RESULTADOS =====")
    print("\n".join(mensagens_log))
    print("======================\n")

    return Response({
        "status": "ok",
        "resultados": resultados,
    })
