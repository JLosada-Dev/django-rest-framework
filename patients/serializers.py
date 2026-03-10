from rest_framework import serializers
from .models import Patient, Insurance, MedicalRecord


class InsuranceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Insurance
        fields = "__all__"


class MedicalRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = MedicalRecord
        fields = "__all__"


class PatientSerializer(serializers.ModelSerializer):
    insurances = InsuranceSerializer(many=True, read_only=True)
    medical_records = MedicalRecordSerializer(many=True, read_only=True)

    class Meta:
        model = Patient
        fields = "__all__"
