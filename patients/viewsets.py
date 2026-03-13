# ============================================================
# Enfoque 2: ModelViewSet + DefaultRouter
# Documentación: https://www.django-rest-framework.org/api-guide/viewsets/#modelviewset
#
# Una sola clase por recurso reemplaza las dos clases del Enfoque 1 (Generic Views).
# El router genera automáticamente las siguientes acciones:
#   list            → GET    /recurso/
#   create          → POST   /recurso/
#   retrieve        → GET    /recurso/{id}/
#   update          → PUT    /recurso/{id}/
#   partial_update  → PATCH  /recurso/{id}/   ← no disponible en Generic Views
#   destroy         → DELETE /recurso/{id}/
#
# Para ver el enfoque alternativo con Generic Views ver: views.py
# Para ver cómo se registran las URLs de este enfoque ver: urls.py
# ============================================================

from drf_spectacular.utils import extend_schema_view, extend_schema
from rest_framework.viewsets import ModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Patient, Insurance, MedicalRecord
from .serializers import (
    PatientSerializer,
    InsuranceSerializer,
    MedicalRecordSerializer,
)


@extend_schema_view(
    list=extend_schema(tags=["Patients"]),
    create=extend_schema(tags=["Patients"]),
    retrieve=extend_schema(tags=["Patients"]),
    update=extend_schema(tags=["Patients"]),
    partial_update=extend_schema(tags=["Patients"]),
    destroy=extend_schema(tags=["Patients"]),
)
class PatientViewSet(ModelViewSet):
    serializer_class = PatientSerializer
    queryset = Patient.objects.all()

    @action (["GET"], detail=True, url_path="medical-records")
    def get_medical_records(self, request, pk=None):
        patient = self.get_object()
        medical_records = patient.medical_records.all()
        serializer = MedicalRecordSerializer(medical_records, many=True)
        return Response(serializer.data)


@extend_schema_view(
    list=extend_schema(tags=["Insurances"]),
    create=extend_schema(tags=["Insurances"]),
    retrieve=extend_schema(tags=["Insurances"]),
    update=extend_schema(tags=["Insurances"]),
    partial_update=extend_schema(tags=["Insurances"]),
    destroy=extend_schema(tags=["Insurances"]),
)
class InsuranceViewSet(ModelViewSet):
    serializer_class = InsuranceSerializer
    queryset = Insurance.objects.all()


@extend_schema_view(
    list=extend_schema(tags=["Medical Records"]),
    create=extend_schema(tags=["Medical Records"]),
    retrieve=extend_schema(tags=["Medical Records"]),
    update=extend_schema(tags=["Medical Records"]),
    partial_update=extend_schema(tags=["Medical Records"]),
    destroy=extend_schema(tags=["Medical Records"]),
)
class MedicalRecordViewSet(ModelViewSet):
    serializer_class = MedicalRecordSerializer
    queryset = MedicalRecord.objects.all()
