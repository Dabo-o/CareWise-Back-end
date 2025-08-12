from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Paciente, Prontuario, Medico, Enfermeiro, AcaoUsuario, Consultas, Historico, Exame

class AcaoUsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = AcaoUsuario
        fields = '__all__'

        extra_kwargs = {
            'id': {'read_only': True},
            'criacao': {'read_only': True},
            'atualizado_em': {'read_only': True},
            'ativo': {'read_only': True},
        }

class PacienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Paciente
        fields = ("id", "nome", "sexo", "idade", "imc", "alcool", "altura_m", "peso_kg", "historico_familiar_diabetes",
                   "historico_familiar_hipertensao", "historico_familiar_asma", "historico_familiar_osseo",
                   "historico_familiar_obesidade", "historico_familiar_renal", "historico_familiar_cardiovascular", 
                   "obeso", "diabetes", "fumante", "atividade_fisica", "medico_responsavel", "nota", 'criacao', 'atualizado_em', 'ativo')
        extra_kwargs = {
            'id': {'read_only': True},
            'criacao': {'read_only': True},
            'atualizado_em': {'read_only': True},
            'ativo': {'read_only': True},
        }
class ProntuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Prontuario
        fields = ("id","paciente", 'glicose', 'criacao', 'atualizado_em', 'ativo')
        
        extra_kwargs = {
            'id': {'read_only': True},
            'criacao': {'read_only': True},
            'atualizado_em': {'read_only': True},
            'ativo': {'read_only': True},
        }

class MedicoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Medico
        fields = ("id","nome", 'user', 'criacao', 'atualizado_em', 'ativo')
        extra_kwargs = {
            'id': {'read_only': True},
            'criacao': {'read_only': True},
            'atualizado_em': {'read_only': True},
            'ativo': {'read_only': True},
        }

class EnfermeiroSerializer(serializers.ModelSerializer):
    class Meta:
        model = Enfermeiro
        fields = ("id", "nome", 'user', 'criacao', 'atualizado_em', 'ativo')
        extra_kwargs = {
            'id': {'read_only': True},
            'criacao': {'read_only': True},
            'atualizado_em': {'read_only': True},
            'ativo': {'read_only': True},
        }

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
    
class ConsultasSerializer(serializers.ModelSerializer):
    class Meta:
        model = Consultas
        fields = ("id", "id_prontuario", 'id_medico', 'diagnostico', 'criacao', 'atualizado_em', 'ativo')
        extra_kwargs = {
            'id': {'read_only': True},
            'criacao': {'read_only': True},
            'atualizado_em': {'read_only': True},
            'ativo': {'read_only': True},
        }
class ExameSerializer(serializers.ModelSerializer):
    class Meta:
        model = Exame
        fields = ("id", "id_consulta", 'tipo_exame', 'data_solicitacao','data_resultado', 'resultado', 'criacao', 'atualizado_em', 'ativo')
        extra_kwargs = {
            'id': {'read_only': True},
            'criacao': {'read_only': True},
            'atualizado_em': {'read_only': True},
            'ativo': {'read_only': True},
        }

class HistoricoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Historico
        fields = ("id", "id_paciente", 'doenca','data_diagnostico', 'observacoes', 'criacao', 'atualizado_em', 'ativo')
        extra_kwargs = {
            'id': {'read_only': True},
            'criacao': {'read_only': True},
            'atualizado_em': {'read_only': True},
            'ativo': {'read_only': True},
        }
# class IAInputSerializer(serializers.Serializer):
#     idade = serializers.IntegerField()
#     glicemia_em_jejum = serializers.FloatField()
#     hbA1c = serializers.FloatField()
#     ttgo = serializers.FloatField()
#     imc = serializers.FloatField()
#     alcool = serializers.IntegerField()
#     atividade_fisica = serializers.IntegerField()
#     historico_familiar_diabetes = serializers.IntegerField()
#     uso_de_medicamentos_diabetes = serializers.IntegerField()
#     sintomas_classicos_diabetes = serializers.IntegerField()

# class IAInputALLSerializer(serializers.Serializer):
#     idade = serializers.IntegerField()
#     glicemia_em_jejum = serializers.FloatField()
#     hbA1c = serializers.FloatField()
#     ttgo = serializers.FloatField()
#     imc = serializers.FloatField()
#     alcool = serializers.IntegerField()
#     atividade_fisica = serializers.IntegerField()
#     historico_familiar_diabetes = serializers.IntegerField()
#     uso_de_medicamentos_diabetes = serializers.IntegerField()
#     sintomas_classicos_diabetes = serializers.IntegerField()
#     sexo = serializers.CharField()
#     baixo_peso = serializers.IntegerField()
#     deficiencia_calcio = serializers.IntegerField()
#     deficiencia_vitamina_d = serializers.IntegerField()
#     historico_familiar_ossea = serializers.IntegerField()
#     fumante = serializers.IntegerField()
#     doencas_autoimunes = serializers.IntegerField()
#     uso_corticoides = serializers.IntegerField()