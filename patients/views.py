from drf_spectacular.utils import extend_schema
from rest_framework.generics import (
    ListAPIView,
    CreateAPIView,
    RetrieveUpdateDestroyAPIView,
)

from .models import Patient, Insurance, MedicalRecord
from .serializers import PatientSerializer, InsuranceSerializer, MedicalRecordSerializer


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
