from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Base(models.Model):
    criacao = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)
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

    imc = models.FloatField()
    alcool = models.BooleanField()
    altura_m = models.FloatField()
    peso_kg = models.FloatField()

    historico_familiar_diabetes = models.BooleanField() 
    historico_familiar_hipertensao = models.BooleanField() 
    historico_familiar_asma = models.BooleanField() 
    historico_familiar_osseo = models.BooleanField() 
    historico_familiar_obesidade = models.BooleanField() 
    historico_familiar_renal = models.BooleanField()
    historico_familiar_cardiovascular = models.BooleanField()

    obeso = models.BooleanField()
    diabetes = models.BooleanField()
 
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
    diagnostico = models.CharField()

class Exame(Base):
    id_consulta = models.ForeignKey(Consultas, null=True, on_delete=models.SET_NULL)
    tipo_exame = models.CharField(max_length=100)
    data_solicitacao = models.DateField((""), auto_now=False, auto_now_add=False)
    data_resultado = models.DateField()
    resultado = models.CharField()

class Historico(Base):
    id_paciente = models.ForeignKey(Paciente, null=True, on_delete=models.SET_NULL)
    doenca = models.CharField(null=False)
    data_diagnostico = models.DateField((""), auto_now=False, auto_now_add=False)
    observacoes = models.CharField()


 
 

