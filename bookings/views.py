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

from .models import Appointment, MedicalNote
from .serializers import AppointmentSerializer, MedicalNoteSerializer


# ------------------------------------------------------------
# Appointments
# ------------------------------------------------------------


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


# ------------------------------------------------------------
# Appointment Notes
# ------------------------------------------------------------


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
