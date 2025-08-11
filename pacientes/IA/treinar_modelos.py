# ////////////////////////////// TREINAR E CRIAR OS MODELOS ///////////////////////////////////

import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import joblib
import os
from sklearn.metrics import classification_report

from sklearn.metrics import accuracy_score
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay
import matplotlib.pyplot as plt

from sklearn.impute import SimpleImputer
import numpy as np

def binarizar_colunas(df):
    # Converte 'sim' para 1, 'nao' para 0
    return df.replace({'sim': 1, 'não': 0})

def binarizar_colunas2(df):
    # Converte 'sim' para 1, 'nao' para 0
    return df.replace({'F': 0, 'M': 1})

def binarizar_colunas3(df):
    # Converte 'sim' para 1, 'nao' para 0
    return df.replace({'feminino': 0, 'masculino': 1})


def treinar_modelo(path_csv, coluna_alvo, nome_modelo):
    df = pd.read_csv(path_csv)
    df = binarizar_colunas(df)
    df = binarizar_colunas2(df)
    df = binarizar_colunas3(df)

    X = df.drop(columns=[coluna_alvo])
    y = df[coluna_alvo]


    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    imputer = SimpleImputer(missing_values=np.nan, strategy='mean')
    X = imputer.fit_transform(X)

    clf = RandomForestClassifier(
        n_estimators=100,      # Número de árvores
        max_depth=5,          # Profundidade máxima de cada árvore
        min_samples_split=10,   # Mínimo de amostras para dividir um nó
        class_weight="balanced" # Balanceia classes desiguais
    )
    clf.fit(X_train, y_train)

    os.makedirs("pacientes/IA/modelos", exist_ok=True)
    joblib.dump(clf, f"pacientes/IA/modelos/{nome_modelo}.pkl")
    print(f"Modelo '{nome_modelo}' treinado com sucesso.")

    # Avaliação com matriz de confusão
    y_pred = clf.predict(X_test)
    cm = confusion_matrix(y_test, y_pred, labels=[0, 1])
    print("Relatório de Classificação:")
    print(classification_report(y_test, y_pred))
    print("Matriz de Confusão:")
    print(cm)
    train_acc = accuracy_score(y_train, clf.predict(X_train))
    test_acc = accuracy_score(y_test, clf.predict(X_test))

    print(f"Acurácia treino: {train_acc:.2f}")
    print(f"Acurácia teste: {test_acc:.2f}")

    # Exibir matriz graficamente
    disp = ConfusionMatrixDisplay(confusion_matrix=cm)
    disp.plot()
    plt.title(f"Matriz de Confusão - {nome_modelo}")
    plt.show()



# Treinar para diabetes
treinar_modelo("pacientes/IA/dados/dados_diabetes.csv", "tem_diabetes", "modelo_diabetes")

# Treinar para hipertensão
treinar_modelo("pacientes/IA/dados/dados_hipertensao.csv", "tem_hipertensao", "modelo_hipertensao")

# Treinar para DRC
treinar_modelo("pacientes/IA/dados/dados_drc.csv", "tem_drc", "modelo_drc")

# Treinar para DPOC
treinar_modelo("pacientes/IA/dados/dados_dpoc.csv", "tem_dpoc", "modelo_dpoc")

# Treinar para ASMA
treinar_modelo("pacientes/IA/dados/dados_asma.csv", "tem_asma", "modelo_asma")

# Treinar para Obesidade
treinar_modelo("pacientes/IA/dados/dados_obesidade.csv", "tem_obesidade", "modelo_obesidade")

# Treinar para AIDS
treinar_modelo("pacientes/IA/dados/dados_aids.csv", "tem_aids", "modelo_aids")

# Treinar para Óssea
treinar_modelo("pacientes/IA/dados/dados_ossea.csv", "tem_doenca_ossea", "modelo_ossea")

# Treinar para Cardiovascular
treinar_modelo("pacientes/IA/dados/dados_cardiovascular.csv", "tem_doenca_cardiovascular", "modelo_cardiovascular")
