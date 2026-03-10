from rest_framework import serializers
from .models import Appointment, MedicalNote


class MedicalNoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = MedicalNote
        fields = "__all__"


class AppointmentSerializer(serializers.ModelSerializer):
    medical_notes = MedicalNoteSerializer(many=True, read_only=True)

    class Meta:
        model = Appointment
        fields = "__all__"
