from django.contrib import admin
from .models import Paciente, Medico, Enfermeiro, Prontuario

@admin.register(Paciente)
class PacienteAdmin(admin.ModelAdmin):
    list_display = ('nome', 'idade', 'sexo', 'fumante', 'atividade_fisica', 'medico_responsavel', 'nota',)
    search_fields = ('nome',)
    list_filter = ('ativo',)

@admin.register(Medico)
class MedicoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'user')
    search_fields = ('nome',)
    list_filter = ('ativo',)

@admin.register(Enfermeiro)
class EnfermeiroAdmin(admin.ModelAdmin):
    list_display = ('nome', 'user')
    search_fields = ('nome',)
    list_filter = ('ativo',)

@admin.register(Prontuario)
class ProntuarioAdmin(admin.ModelAdmin):
    list_display = ('paciente_id', 'glicose')
    search_fields = ('nome',)
    list_filter = ('ativo',)

