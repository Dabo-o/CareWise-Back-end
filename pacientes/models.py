from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Base(models.Model):
    criacao = models.DateField(auto_now_add=True),
    atualizado_em = models.DateField(auto_now=True)
    ativo = models.BooleanField(default=True)

class AcaoUsuario(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    acao = models.CharField(max_length=100)  # ex: "entrou na loja", "visualizou produto"
    timestamp = models.DateTimeField(auto_now_add=True)
    paciente = models.ForeignKey("paciente", null=True, blank=True, on_delete=models.SET_NULL)
    detalhes = models.TextField(blank=True)  # opcional, para info adicional (ex: navegador, IP)

    def __str__(self):
        return f'{self.usuario} fez {self.acao} em {self.timestamp}'

class Medico(Base):
    nome = models.CharField(max_length=30)
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='medico')

class Enfermeiro(Base):
    nome = models.CharField(max_length=30)
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='enfermeiro')

class Paciente(Base):
    nome = models.CharField(max_length=30)
    idade = models.IntegerField()   
    sexo = models.CharField()
    fumante = models.BooleanField()
    atividade_fisica = models.BooleanField()
    medico_responsavel = models.ForeignKey("Medico", null=True, blank=True, on_delete=models.SET_NULL)
    nota = models.TextField()

class Prontuario(Base):
    paciente_id = models.ForeignKey("Paciente", null=True, blank=True, on_delete=models.SET_NULL)
    glicose = models.IntegerField()

class Consultas(Base):
    id_prontuario = models.ForeignKey("Prontuario", null=True, blank=True, on_delete=models.SET_NULL)
    id_medico = models.ForeignKey("Medico", null=True, blank=True, on_delete=models.SET_NULL)

# class Diagnostico(Base):
#     id_exame = models.ForeignKey("Prontuario", null=True, blank=True, on_delete=models.SET_NULL)
#     id_consulta = models.ForeignKey("Prontuario", null=True, blank=True, on_delete=models.SET_NULL)
#     id_paciente = models.ForeignKey("Prontuario", null=True, blank=True, on_delete=models.SET_NULL)
#     tipo_exame = 
#     data_solicitacao =
#     data_resultado = 
#     resultado =
#     id_historico_doenca = models.ForeignKey("Prontuario", null=True, blank=True, on_delete=models.SET_NULL)
#     doenca =
#     data_diagnostico =
#     observacoes = 
 

