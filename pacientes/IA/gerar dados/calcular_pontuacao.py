#Sistema de pontoação para determinar se paciente tem a doença

# Diabetes - pontuação máxima 100
def calcular_pontuacao_diabetes(**kwargs):
    pontuacao = 0

    # Idade (fator de risco moderado)
    idade = kwargs.get('idade', 0)
    if idade >= 60:
        pontuacao += 8
    elif idade >= 45:
        pontuacao += 4

    # Glicemia em jejum (fator diagnóstico muito forte)
    glicemia_em_jejum = kwargs.get('glicemia_em_jejum', 0)
    if glicemia_em_jejum >= 200:
        pontuacao += 30
    elif glicemia_em_jejum >= 126:
        pontuacao += 20
    elif 100 <= glicemia_em_jejum < 126:
        pontuacao += 8

    # HbA1c (fator diagnóstico muito forte)
    hbA1c = kwargs.get('hbA1c', 0)
    if hbA1c >= 8.0:
        pontuacao += 25
    elif hbA1c >= 6.5:
        pontuacao += 18
    elif 5.7 <= hbA1c < 6.5:
        pontuacao += 6

    # TTGO (fator diagnóstico moderado)
    ttgo = kwargs.get('ttgo', 0)
    if ttgo >= 200:
        pontuacao += 15
    elif 140 <= ttgo < 200:
        pontuacao += 6

    # IMC (fator de risco leve a moderado)
    imc = kwargs.get('imc', 0)
    if imc >= 40:
        pontuacao += 10
    elif 35 <= imc < 40:
        pontuacao += 8
    elif 30 <= imc < 35:
        pontuacao += 6
    elif 25 <= imc < 30:
        pontuacao += 3

    # Atividade física (sedentarismo)
    if kwargs.get('atividade_fisica', 0) == 1.0:
        pontuacao += 3

    # Álcool (excesso)
    if kwargs.get('alcool', 0) == 1.0:
        pontuacao += 2

    # Histórico familiar de diabetes
    if kwargs.get('historico_familiar_diabetes', 0) == 1.0:
        pontuacao += 5

    # Uso de medicamentos para diabetes (indicador fortíssimo de diagnóstico confirmado)
    if kwargs.get('uso_de_medicamentos_diabetes', 0) == 1.0:
        pontuacao += 25

    # Sintomas clássicos de diabetes
    if kwargs.get('sintomas_classicos_diabetes', 0) == 1.0:
        pontuacao += 8

    # Garante que não ultrapasse 100
    return min(pontuacao, 100)


# Hipertensão - pontuação máxima 100
def calcular_pontuacao_hipertensao(**kwargs):
    pontuacao = 0

    # Idade (risco moderado)
    idade = kwargs.get('idade', 0)
    if idade >= 65:
        pontuacao += 8
    elif 45 <= idade < 65:
        pontuacao += 4

    # Pressão arterial sistólica (PAS) - diagnóstico forte
    pas = kwargs.get('pas', 0)
    if pas >= 160:
        pontuacao += 25
    elif 140 <= pas < 160:
        pontuacao += 18
    elif 130 <= pas < 140:
        pontuacao += 8

    # Pressão arterial diastólica (PAD) - diagnóstico forte
    pad = kwargs.get('pad', 0)
    if pad >= 100:
        pontuacao += 25
    elif 90 <= pad < 100:
        pontuacao += 18
    elif 80 <= pad < 90:
        pontuacao += 8

    # IMC (risco leve a moderado)
    imc = kwargs.get('imc', 0)
    if imc >= 35:
        pontuacao += 8
    elif 30 <= imc < 35:
        pontuacao += 6
    elif 25 <= imc < 30:
        pontuacao += 3

    # Atividade física (sedentarismo)
    if kwargs.get('atividade_fisica', 0) == 1.0:
        pontuacao += 3

    # Álcool (excesso)
    if kwargs.get('alcool', 0) == 1.0:
        pontuacao += 2

    # Fumante
    if kwargs.get('fumante', 0) == 1.0:
        pontuacao += 6

    # Histórico familiar de hipertensão
    if kwargs.get('historico_familiar_hipertensao', 0) == 1.0:
        pontuacao += 5

    # Uso de medicamentos para hipertensão (indicador fortíssimo de diagnóstico confirmado)
    if kwargs.get('uso_de_medicamentos_hipertensao', 0) == 1.0:
        pontuacao += 25

    # Garante que não ultrapasse 100
    return min(pontuacao, 100)


# DRC - pontuação máxima 100
def calcular_pontuacao_drc(**kwargs):
    pontuacao = 0

    # Idade (risco leve)
    idade = kwargs.get('idade', 0)
    if idade >= 60:
        pontuacao += 5

    # Hipertensão
    if kwargs.get('hipertensao', 0) == 1.0:
        pontuacao += 8

    # Pressão arterial sistólica
    pas = kwargs.get('pressao_sistolica', 0)
    if pas >= 160:
        pontuacao += 5
    elif 140 <= pas < 160:
        pontuacao += 3

    # Pressão arterial diastólica
    pad = kwargs.get('pressao_diastolica', 0)
    if pad >= 100:
        pontuacao += 5
    elif 90 <= pad < 100:
        pontuacao += 3

    # Diabetes
    if kwargs.get('diabetes', 0) == 1.0:
        pontuacao += 8

    # Glicose (só conta extra se já for diabético)
    glicose = kwargs.get('glicose', 0)
    if glicose >= 126 and kwargs.get('diabetes', 0) == 1.0:
        pontuacao += 2

    # Histórico familiar renal
    if kwargs.get('historico_familiar_renal', 0) == 1.0:
        pontuacao += 5

    # TFGe (principal marcador)
    tfge = kwargs.get('tfge', 0)
    if tfge < 15:
        pontuacao += 30
    elif 15 <= tfge < 30:
        pontuacao += 24
    elif 30 <= tfge < 45:
        pontuacao += 18
    elif 45 <= tfge < 60:
        pontuacao += 12
    elif 60 <= tfge < 90:
        pontuacao += 6

    # Albuminúria (marcador importante)
    albuminuria = kwargs.get('albuminuria', 0)
    if albuminuria == 1.0 or albuminuria >= 300:
        pontuacao += 20
    elif 30 <= albuminuria < 300:
        pontuacao += 10

    # Creatinina
    creatinina = kwargs.get('creatinina', 0)
    if creatinina >= 2.0:
        pontuacao += 15
    elif 1.5 <= creatinina < 2.0:
        pontuacao += 8

    # Ureia (peso baixo)
    ureia = kwargs.get('ureia', 0)
    if ureia > kwargs.get('limite_ureia', 40):
        pontuacao += 2

    # Hemoglobina baixa
    hemoglobina = kwargs.get('hemoglobina', 0)
    if hemoglobina < 12:
        pontuacao += 5

    # Potássio
    potassio = kwargs.get('potassio', 0)
    if potassio >= 6.0:
        pontuacao += 8
    elif potassio >= 5.5:
        pontuacao += 4

    # Proteinúria
    if kwargs.get('proteinuria', 0) == 1.0:
        pontuacao += 10

    # Garante que não ultrapasse 100
    return min(pontuacao, 100)


# DPOC (Doença Pulmonar Obstrutiva Crônica)
def calcular_pontuacao_pulmonar(**kwargs):
    pontuacao = 0
    
    # Idade (maior peso para idades mais avançadas)
    idade = kwargs.get('idade', 0)
    if idade >= 60:
        pontuacao += 10
    elif 40 <= idade < 60:
        pontuacao += 5
    
    # Tabagismo (fumante atual ou ex-fumante, conta apenas o maior risco)
    fumante = kwargs.get('fumante', 0) == 1.0
    ex_fumante = kwargs.get('ex_fumante', 0) == 1.0
    if fumante:
        pontuacao += 25
    elif ex_fumante:
        pontuacao += 15
    
    # Exposição a poluentes
    if kwargs.get('exposicao_a_poluentes', 0) == 1.0:
        pontuacao += 15
    
    # Sintomas respiratórios
    if kwargs.get('tosse', 0) == 1.0:
        pontuacao += 10
    if kwargs.get('falta_de_ar', 0) == 1.0:
        pontuacao += 15
    if kwargs.get('sibilancia', 0) == 1.0:
        pontuacao += 10
    
    # Capacidade pulmonar (VEF1/CVF)
    capacidade_pulmonar = kwargs.get('capacidade_pulmonar', 0)
    if capacidade_pulmonar < 0.70:  # Redução grave
        pontuacao += 20
    elif capacidade_pulmonar < 0.80:  # Redução moderada
        pontuacao += 10
    
    return pontuacao


# Asma
def calcular_pontuacao_asma(**kwargs):
    pontuacao = 0
    
    # Idade (maior risco em início precoce <18 ou tardio >40)
    idade = kwargs.get('idade', 0)
    if idade < 18 or idade > 40:
        pontuacao += 5
    
    # Exposição a alérgenos
    if kwargs.get('exposicao_alergenos', 0) == 1.0:
        pontuacao += 10
    
    # Fumante passivo
    if kwargs.get('fumante_passivo', 0) == 1.0:
        pontuacao += 10
    
    # Infecções respiratórias frequentes
    if kwargs.get('infeccoes_respiratorias_frequentes', 0) == 1.0:
        pontuacao += 10
    
    # Histórico familiar
    if kwargs.get('historico_familiar_asma', 0) == 1.0:
        pontuacao += 10
    
    # Dispneia
    if kwargs.get('dispneia', 0) == 1.0:
        pontuacao += 15
    
    # Sibilância
    if kwargs.get('sibilancia', 0) == 1.0:
        pontuacao += 15
    
    # Tosse
    if kwargs.get('tosse', 0) == 1.0:
        pontuacao += 10
    
    # Obstrução de vias respiratórias (critério mais forte)
    if kwargs.get('obstrucao_vias_respiratorias', 0) == 1.0:
        pontuacao += 25
    
    return pontuacao


# AIDS / HIV
def calcular_pontuacao_hiv(**kwargs):
    pontuacao = 0
    
    # Múltiplos parceiros sexuais
    if kwargs.get('parceiros_sexuais', 0) > 1:
        pontuacao += 10
    
    # Uso de preservativo (proteção parcial)
    if kwargs.get('uso_preservativo', 0) == 1.0:
        pontuacao += 0  # Não soma risco extra
    else:
        pontuacao += 10
    
    # Relação sexual sem proteção
    if kwargs.get('relacao_sexual_sem_protecao', 0) == 1.0:
        pontuacao += 15
    
    # Uso de drogas injetáveis
    if kwargs.get('drogas_injetaveis', 0) == 1.0:
        pontuacao += 20
    
    # Transfusão sanguínea (histórico)
    if kwargs.get('transfusao_sanguinea', 0) == 1.0:
        pontuacao += 15
    
    # Relação com pessoa HIV+
    if kwargs.get('relacao_com_pessoa_hiv', 0) == 1.0:
        pontuacao += 20
    
    # Sintomas iniciais sugestivos
    if kwargs.get('sintomas_iniciais', 0) == 1.0:
        pontuacao += 10
    
    # Contagem de células CD4
    cd4 = kwargs.get('quantidade_celulas_por_milimetro_cubico', 0)
    if cd4 < 200:
        pontuacao += 25
    elif 200 <= cd4 < 500:
        pontuacao += 15
    
    return pontuacao


#Obesidade
def calcular_pontuacao_obesidade(**kwargs):
    pontuacao = 0
    imc = kwargs.get('imc', 0)
    if imc >= 40:
        pontuacao += 50  # antes 80
    elif 35 <= imc < 40:
        pontuacao += 35  # antes 60
    elif 30 <= imc < 35:
        pontuacao += 25  # antes 40
    elif 25 <= imc < 30:
        pontuacao += 10  # antes 20

    
    # Atividade física
    if kwargs.get('atividade_fisica', 0) == 1.0:  # 1.0 = inativo
        pontuacao += 10
    
    # Alimentação ruim
    if kwargs.get('alimentacao_ruim', 0) == 1.0:
        pontuacao += 10
    
    # Histórico familiar
    if kwargs.get('historico_familiar_obesidade', 0) == 1.0:
        pontuacao += 10
    
    # Distúrbio metabólico
    if kwargs.get('disturbio_metabolico', 0) == 1.0:
        pontuacao += 15
    
    return pontuacao

def calcular_pontuacao_osteoporose(**kwargs):
    pontuacao = 0

    # Idade
    idade = kwargs.get('idade', 0)
    if idade >= 65:
        pontuacao += 15
    elif 50 <= idade < 65:
        pontuacao += 8

    # Sexo (feminino)
    if kwargs.get('sexo', 1.0) == 0.0:
        pontuacao += 15

    # Atividade física (inatividade)
    if kwargs.get('atividade_fisica', 0) == 1.0:
        pontuacao += 5

    # Baixo peso
    if kwargs.get('baixo_peso', 0) == 1.0:
        pontuacao += 8

    # Deficiência de cálcio
    if kwargs.get('deficiencia_calcio', 0) == 1.0:
        pontuacao += 8

    # Deficiência de vitamina D
    if kwargs.get('deficiencia_vitamina_d', 0) == 1.0:
        pontuacao += 10

    # Histórico familiar de osteoporose
    if kwargs.get('historico_familiar_osseo', 0) == 1.0:
        pontuacao += 10

    # Fumante
    if kwargs.get('fumante', 0) == 1.0:
        pontuacao += 6

    # Álcool
    if kwargs.get('alcool', 0) == 1.0:
        pontuacao += 6

    # Doenças autoimunes
    if kwargs.get('doencas_autoimunes', 0) == 1.0:
        pontuacao += 7

    # Uso de corticoides
    if kwargs.get('uso_corticoides', 0) == 1.0:
        pontuacao += 10

    # Garante que não ultrapasse 100
    return min(pontuacao, 100)


def calcular_pontuacao_cardiovascular(**kwargs):
    pontuacao = 0

    # Idade
    idade = kwargs.get('idade', 0)
    if idade >= 75:
        pontuacao += 12
    elif 60 <= idade < 75:
        pontuacao += 8
    elif 40 <= idade < 60:
        pontuacao += 4

    # Sexo (masculino)
    if kwargs.get('sexo', 0) == 1.0:
        pontuacao += 3

    # Fumante
    if kwargs.get('fumante', 0) == 1.0:
        pontuacao += 15

    # Obeso
    if kwargs.get('obeso', 0) == 1.0:
        pontuacao += 8

    # Colesterol alto
    if kwargs.get('colesterol_alto', 0) == 1.0:
        pontuacao += 10

    # Hipertensão
    if kwargs.get('hipertensao', 0) == 1.0:
        pontuacao += 12

    # Diabetes
    if kwargs.get('diabetes', 0) == 1.0:
        pontuacao += 12

    # Atividade física (inatividade)
    if kwargs.get('atividade_fisica', 0) == 1.0:
        pontuacao += 5

    # Histórico familiar
    if kwargs.get('historico_familiar_cardiovascular', 0) == 1.0:
        pontuacao += 8

    # Pressão sistólica
    pas = kwargs.get('pressao_sistolica', 0)
    if pas >= 160:
        pontuacao += 5
    elif 140 <= pas < 160:
        pontuacao += 3

    return min(pontuacao, 100)



# Função para imprimir resultados formatados
def imprimir_resultados(paciente):
    print("\n" + "="*50)
    print(f"RESULTADOS PARA PACIENTE: {paciente.get('nome', 'Não informado')}")
    print("="*50)
    
    doencas = {
        'Diabetes': calcular_pontuacao_diabetes,
        'Hipertensão': calcular_pontuacao_hipertensao,
        'Doença Renal Crônica': calcular_pontuacao_drc,
        'Doença Pulmonar (DCOP)': calcular_pontuacao_pulmonar,
        'Asma': calcular_pontuacao_asma,
        'HIV/AIDS': calcular_pontuacao_hiv,
        'Obesidade': calcular_pontuacao_obesidade,
        'Osteoporose': calcular_pontuacao_osteoporose,
        'Doença Cardiovascular': calcular_pontuacao_cardiovascular
    }
    
    for doenca, funcao in doencas.items():
        pontuacao = funcao(**paciente)
        print(f"\n{doenca.upper()}: {pontuacao} pontos")
        
        # Interpretação básica
        if doenca == 'Diabetes':
            if pontuacao >= 70: print("  → Risco muito alto (provável diabetes)")
            elif pontuacao >= 40: print("  → Risco alto (pré-diabetes ou diabetes não controlado)")
            elif pontuacao >= 20: print("  → Risco moderado")
            else: print("  → Risco baixo")
        
        elif doenca in ['Hipertensão', 'Doença Cardiovascular']:
            if pontuacao > 60: print("  → Risco muito alto")
            elif pontuacao > 30: print("  → Risco alto")
            else: print("  → Risco baixo/moderado")
        
        elif doenca == 'Obesidade':
            if pontuacao >= 60: print("  → Obesidade grave (Grau II/III)")
            elif pontuacao >= 40: print("  → Obesidade (Grau I)")
            elif pontuacao >= 20: print("  → Sobrepeso")
            else: print("  → Peso normal")
        
        else:  # Interpretação genérica para outras doenças
            if pontuacao > 50: print("  → Risco muito alto")
            elif pontuacao > 25: print("  → Risco alto")
            elif pontuacao > 10: print("  → Risco moderado")
            else: print("  → Risco baixo")

# Exemplo de uso
paciente_exemplo = {
    'nome': 'João da Silva',
    'idade': 58,
    'sexo': 1.0,  # masculino
    'imc': 32,
    'glicemia_em_jejum': 110,
    'hbA1c': 6.2,
    'pas': 148,
    'pad': 92,
    'atividade_fisica': 1.0,  # inativo
    'fumante': 1.0,
    'historico_familiar_diabetes': 1.0,
    'capacidade_pulmonar': 0.68,
    'albuminuria': 25,
    'tfge': 78,
    'uso_corticoides': 0.0,
    'colesterol_alto': 1.0
}

imprimir_resultados(paciente_exemplo)