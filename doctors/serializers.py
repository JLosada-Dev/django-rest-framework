from rest_framework import serializers
from .models import Doctor, Department, DoctorAvailability, MedicalNote


class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = "__all__"


class DoctorAvailabilitySerializer(serializers.ModelSerializer):
    class Meta:
        model = DoctorAvailability
        fields = "__all__"


class MedicalNoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = MedicalNote
        fields = "__all__"


class DoctorSerializer(serializers.ModelSerializer):
    availabilities = DoctorAvailabilitySerializer(many=True, read_only=True)
    medical_notes = MedicalNoteSerializer(many=True, read_only=True)

    class Meta:
        model = Doctor
        fields = "__all__"
