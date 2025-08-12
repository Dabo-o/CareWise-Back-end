from django.contrib import admin
from .models import Paciente, Medico, Enfermeiro, Prontuario, Historico, Exame, Consultas

@admin.register(Paciente)
class PacienteAdmin(admin.ModelAdmin):
    list_display = ('nome', 'idade', 'sexo', 'fumante', 'atividade_fisica', 'medico_responsavel', 'nota', 'ativo', 'criacao', 'atualizado_em',)
    search_fields = ('nome',)
    list_filter = ('ativo',)

@admin.register(Medico)
class MedicoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'user', 'ativo', 'criacao', 'atualizado_em',)
    search_fields = ('nome',)
    list_filter = ('ativo',)

@admin.register(Enfermeiro)
class EnfermeiroAdmin(admin.ModelAdmin):
    list_display = ('nome', 'user', 'ativo', 'criacao', 'atualizado_em',)
    search_fields = ('nome',)
    list_filter = ('ativo',)

@admin.register(Prontuario)
class ProntuarioAdmin(admin.ModelAdmin):
    list_display = ('paciente_id', 'glicose', 'ativo', 'criacao', 'atualizado_em',)
    search_fields = ('nome',)
    list_filter = ('ativo',)

@admin.register(Exame)
class ExameAdmin(admin.ModelAdmin):
    list_display = ('id_consulta', 'tipo_exame', 'data_solicitacao', 'data_resultado', 'resultado', 'ativo', 'criacao', 'atualizado_em',)
    search_fields = ('nome',)
    list_filter = ('ativo',)

@admin.register(Historico)
class HistoricoAdmin(admin.ModelAdmin):
    list_display = ('id_paciente', 'doenca', 'data_diagnostico', 'observacoes', 'ativo', 'criacao', 'atualizado_em',)
    search_fields = ('nome',)
    list_filter = ('ativo',)

@admin.register(Consultas)
class ConsultasAdmin(admin.ModelAdmin):
    list_display = ('id_prontuario', 'id_medico', 'diagnostico', 'ativo', 'criacao', 'atualizado_em',)
    search_fields = ('nome',)
    list_filter = ('ativo',)


