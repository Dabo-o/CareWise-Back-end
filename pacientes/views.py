from rest_framework import viewsets, status, filters
from rest_framework.views import APIView
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.parsers import MultiPartParser, FormParser

from django.db.models import Avg, Q

from .models import Paciente, Medico, Enfermeiro, Prontuario, AcaoUsuario, Exame, Historico, Consultas
from .serializers import (PacienteSerializer, MedicoSerializer, MedicoRegisterSerializer, EnfermeiroSerializer,
                          ProntuarioSerializer, AcaoUsuarioSerializer, ExameSerializer, HistoricoSerializer, ConsultasSerializer
                          )

from rest_framework.permissions import BasePermission


class IsMedico(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and Medico.objects.filter(user=request.user).exists()

class IsEnfermeiro(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and Enfermeiro.objects.filter(user=request.user).exists()

def registrar_acao(usuario, acao, paciente=None, detalhes=''):
    AcaoUsuario.objects.create(
        usuario=usuario,
        acao=acao,
        paciente=paciente,
        detalhes=detalhes
    )

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout(request):
    try:
        refresh_token = request.data["refresh"]
        token = RefreshToken(refresh_token)
        token.blacklist()
        return Response({"detail": "Logout realizado com sucesso."})
    except Exception as e:
        return Response({"error": "Token inválido ou expirado."}, status=400)
    

class CriarMedicoView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = MedicoRegisterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Médico criado com sucesso!"}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
class CriarEnfermeiroView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = EnfermeiroSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Enfermeiro criado com sucesso!"}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def meu_perfil(request):
    user = request.user
    dataid = {"id": user.id}
    data = {"email": user.email}

    try:
        if hasattr(user, 'medico'):
            data["medico"] = MedicoSerializer(user.medico, context={"request": request}).data
            dataid["medico"] = m=MedicoSerializer(user.medico, context={"resquest": request}).dataid
    except Exception as e:
        data["medico_erro"] = f"Erro ao serializar medico: {str(e)}"

    try:
        if hasattr(user, 'enfermeiro'):
            data["enfermeiro"] = EnfermeiroSerializer(user.enfermeiro, context={"request": request}).data
    except Exception as e:
        data["enfermeiro_erro"] = f"Erro ao serializar enfermeiro: {str(e)}"

    return

class MedicoViewSet(viewsets.ModelViewSet):
    queryset = Medico.objects.all()
    serializer_class = MedicoSerializer
    permission_classes = (IsAuthenticated, )

    def get_queryset(self):
        queryset = super().get_queryset()
        nome = self.request.query_params.get('nome')
        if nome:
            queryset = queryset.filter(nome__icontains=nome)
        return queryset
    
class EnfermeiroViewSet(viewsets.ModelViewSet):
    queryset = Enfermeiro.objects.all()
    serializer_class = EnfermeiroSerializer
    permission_classes = (IsAuthenticated, )

    def get_queryset(self):
        queryset = super().get_queryset()
        nome = self.request.query_params.get('nome')
        if nome:
            queryset = queryset.filter(nome__icontains=nome)
        return queryset
    
class ProntuarioViewSet(viewsets.ModelViewSet):
    queryset = Prontuario.objects.all()
    serializer_class = ProntuarioSerializer
    permission_classes = (IsAuthenticated, )

class PacienteViewSet(viewsets.ModelViewSet):
    queryset = Paciente.objects.all()
    serializer_class = PacienteSerializer
    permission_classes = (IsAuthenticated, )

class ExameViewSet(viewsets.ModelViewSet):
    queryset = Exame.objects.all()
    serializer_class = ExameSerializer
    permission_classes = (IsAuthenticated, )

class HistoricoViewSet(viewsets.ModelViewSet):
    queryset = Historico.objects.all()
    serializer_class = HistoricoSerializer
    permission_classes = (IsAuthenticated, )

class ConsultasViewSet(viewsets.ModelViewSet):
    queryset = Consultas.objects.all()
    serializer_class = ConsultasSerializer
    permission_classes = (IsAuthenticated, )
    
class AcaoUsuarioViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = AcaoUsuario.objects.all().order_by('-timestamp')
    serializer_class = AcaoUsuarioSerializer
    permission_classes = [IsAuthenticated]