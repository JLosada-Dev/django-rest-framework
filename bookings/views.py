from drf_spectacular.utils import extend_schema
from rest_framework.generics import (
    ListAPIView,
    CreateAPIView,
    RetrieveUpdateDestroyAPIView,
)

from .models import Appointment, MedicalNote
from .serializers import AppointmentSerializer, MedicalNoteSerializer


@extend_schema(tags=["Appointments"])
class ListAppointmentsView(ListAPIView, CreateAPIView):
    allowed_methods = ["GET", "POST"]
    serializer_class = AppointmentSerializer
    queryset = Appointment.objects.all()


@extend_schema(tags=["Appointments"])
class DetailAppointmentView(RetrieveUpdateDestroyAPIView):
    allowed_methods = ["GET", "PUT", "DELETE"]
    serializer_class = AppointmentSerializer
    queryset = Appointment.objects.all()


@extend_schema(tags=["Appointment Notes"])
class ListMedicalNotesView(ListAPIView, CreateAPIView):
    allowed_methods = ["GET", "POST"]
    serializer_class = MedicalNoteSerializer
    queryset = MedicalNote.objects.all()


@extend_schema(tags=["Appointment Notes"])
class DetailMedicalNoteView(RetrieveUpdateDestroyAPIView):
    allowed_methods = ["GET", "PUT", "DELETE"]
    serializer_class = MedicalNoteSerializer
    queryset = MedicalNote.objects.all()
