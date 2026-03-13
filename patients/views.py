# ============================================================
# Enfoque 1: Generic Class-Based Views (CBV)
# Documentación: https://www.django-rest-framework.org/api-guide/generic-views/
#
# Patrón: dos clases por recurso
#
#   ListXxxView    → combina ListAPIView + CreateAPIView
#                    maneja GET (listar todos) y POST (crear nuevo)
#
#   DetailXxxView  → usa RetrieveUpdateDestroyAPIView
#                    maneja GET (detalle), PUT (actualizar) y DELETE (eliminar)
#
# Ventaja: control granular sobre cada endpoint.
# Desventaja: más código repetitivo comparado con ViewSets.
#
# Diferencia clave con ViewSets:
#   - PATCH (actualización parcial) NO está disponible aquí.
#   - Las URLs se definen manualmente con path() en urls_generics.py.
#
# Para el enfoque alternativo con ViewSets ver: viewsets.py
# Para las URLs de este enfoque ver: urls_generics.py
# ============================================================

from drf_spectacular.utils import extend_schema
from rest_framework.generics import (
    ListAPIView,
    CreateAPIView,
    RetrieveUpdateDestroyAPIView,
)

from .models import Patient, Insurance, MedicalRecord
from .serializers import PatientSerializer, InsuranceSerializer, MedicalRecordSerializer


# ------------------------------------------------------------
# Patients
# ------------------------------------------------------------


@extend_schema(tags=["Patients"])
class ListPatientsView(ListAPIView, CreateAPIView):
    allowed_methods = ["GET", "POST"]
    serializer_class = PatientSerializer
    queryset = Patient.objects.all()


@extend_schema(tags=["Patients"])
class DetailPatientView(RetrieveUpdateDestroyAPIView):
    allowed_methods = ["GET", "PUT", "DELETE"]
    serializer_class = PatientSerializer
    queryset = Patient.objects.all()


# ------------------------------------------------------------
# Insurances
# ------------------------------------------------------------


@extend_schema(tags=["Insurances"])
class ListInsurancesView(ListAPIView, CreateAPIView):
    allowed_methods = ["GET", "POST"]
    serializer_class = InsuranceSerializer
    queryset = Insurance.objects.all()


@extend_schema(tags=["Insurances"])
class DetailInsuranceView(RetrieveUpdateDestroyAPIView):
    allowed_methods = ["GET", "PUT", "DELETE"]
    serializer_class = InsuranceSerializer
    queryset = Insurance.objects.all()


# ------------------------------------------------------------
# Medical Records
# ------------------------------------------------------------


@extend_schema(tags=["Medical Records"])
class ListMedicalRecordsView(ListAPIView, CreateAPIView):
    allowed_methods = ["GET", "POST"]
    serializer_class = MedicalRecordSerializer
    queryset = MedicalRecord.objects.all()


@extend_schema(tags=["Medical Records"])
class DetailMedicalRecordView(RetrieveUpdateDestroyAPIView):
    allowed_methods = ["GET", "PUT", "DELETE"]
    serializer_class = MedicalRecordSerializer
    queryset = MedicalRecord.objects.all()
