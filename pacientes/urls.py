from django.urls import path, include
from rest_framework.routers import SimpleRouter
from.views import (
    MedicoViewSet, EnfermeiroViewSet, ProntuarioViewSet, PacienteViewSet, AcaoUsuarioViewSet,
    registrar_acao, logout, CriarEnfermeiroView, CriarMedicoView, meu_perfil
)
from.views_2 import prever_todas_doencas

router = SimpleRouter()
router.register('medicos', MedicoViewSet)
router.register('enfermeiros', EnfermeiroViewSet)
router.register('prontuarios', ProntuarioViewSet) 
router.register('pacientes', PacienteViewSet)
router.register(r'acoes', AcaoUsuarioViewSet, basename='acao')



urlpatterns = [
    path("logout/", logout, name="logout"),
    # path('prever_diabetes/', prever_diabetes),
    path('register/', CriarEnfermeiroView.as_view(), name='criar-enfermeiro'),
    path('criar-lojista', CriarMedicoView.as_view(), name='criar-medico'),
    path('meu-perfil/', meu_perfil),
    path('prever_todas/', prever_todas_doencas),

    path('', include(router.urls)),
]
