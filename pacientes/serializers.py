from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Paciente, Prontuario, Medico, Enfermeiro, AcaoUsuario

class AcaoUsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = AcaoUsuario
        fields = '__all__'

class PacienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Paciente
        fields = ("nome", "sexo", "idade", "fumante", "atividade_fisica","medico_responsavel", "nota")

class ProntuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Prontuario
        fields = ("paciente", 'glicose')
        
class MedicoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Medico
        fields = ("nome", 'user')

class EnfermeiroSerializer(serializers.ModelSerializer):
    class Meta:
        model = Enfermeiro
        fields = ("nome" 'user')

class MedicoRegisterSerializer(serializers.Serializer):
    email = serializers.EmailField()
    senha = serializers.CharField(write_only=True)
    nome = serializers.CharField()

    def create(self, validated_data):
        email = validated_data.pop('email')
        senha = validated_data.pop('senha')
        nome = validated_data.pop('nome')

        user = User.objects.create_user(username=email, email=email, password=senha)
        medico = Medico.objects.create(user=user, nome=nome, **validated_data)
        return medico

class IAInputSerializer(serializers.Serializer):
    idade = serializers.IntegerField()
    glicemia_em_jejum = serializers.FloatField()
    hbA1c = serializers.FloatField()
    ttgo = serializers.FloatField()
    imc = serializers.FloatField()
    alcool = serializers.IntegerField()
    atividade_fisica = serializers.IntegerField()
    historico_familiar_diabetes = serializers.IntegerField()
    uso_de_medicamentos_diabetes = serializers.IntegerField()
    sintomas_classicos_diabetes = serializers.IntegerField()

class IAInputALLSerializer(serializers.Serializer):
    idade = serializers.IntegerField()
    glicemia_em_jejum = serializers.FloatField()
    hbA1c = serializers.FloatField()
    ttgo = serializers.FloatField()
    imc = serializers.FloatField()
    alcool = serializers.IntegerField()
    atividade_fisica = serializers.IntegerField()
    historico_familiar_diabetes = serializers.IntegerField()
    uso_de_medicamentos_diabetes = serializers.IntegerField()
    sintomas_classicos_diabetes = serializers.IntegerField()
    sexo = serializers.CharField()
    baixo_peso = serializers.IntegerField()
    deficiencia_calcio = serializers.IntegerField()
    deficiencia_vitamina_d = serializers.IntegerField()
    historico_familiar_ossea = serializers.IntegerField()
    fumante = serializers.IntegerField()
    doencas_autoimunes = serializers.IntegerField()
    uso_corticoides = serializers.IntegerField()