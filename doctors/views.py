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

from .models import Doctor, Department, DoctorAvailability, MedicalNote
from .serializers import (
    DoctorSerializer,
    DepartmentSerializer,
    DoctorAvailabilitySerializer,
    MedicalNoteSerializer,
)


# ------------------------------------------------------------
# Doctors
# ------------------------------------------------------------


@extend_schema(tags=["Doctors"])
class ListDoctorsView(ListAPIView, CreateAPIView):
    allowed_methods = ["GET", "POST"]
    serializer_class = DoctorSerializer
    queryset = Doctor.objects.all()


@extend_schema(tags=["Doctors"])
class DetailDoctorView(RetrieveUpdateDestroyAPIView):
    allowed_methods = ["GET", "PUT", "DELETE"]
    serializer_class = DoctorSerializer
    queryset = Doctor.objects.all()


# ------------------------------------------------------------
# Departments
# ------------------------------------------------------------


@extend_schema(tags=["Departments"])
class ListDepartmentsView(ListAPIView, CreateAPIView):
    allowed_methods = ["GET", "POST"]
    serializer_class = DepartmentSerializer
    queryset = Department.objects.all()


@extend_schema(tags=["Departments"])
class DetailDepartmentView(RetrieveUpdateDestroyAPIView):
    allowed_methods = ["GET", "PUT", "DELETE"]
    serializer_class = DepartmentSerializer
    queryset = Department.objects.all()


# ------------------------------------------------------------
# Doctor Availabilities
# ------------------------------------------------------------


@extend_schema(tags=["Doctor Availabilities"])
class ListDoctorAvailabilitiesView(ListAPIView, CreateAPIView):
    allowed_methods = ["GET", "POST"]
    serializer_class = DoctorAvailabilitySerializer
    queryset = DoctorAvailability.objects.all()


@extend_schema(tags=["Doctor Availabilities"])
class DetailDoctorAvailabilityView(RetrieveUpdateDestroyAPIView):
    allowed_methods = ["GET", "PUT", "DELETE"]
    serializer_class = DoctorAvailabilitySerializer
    queryset = DoctorAvailability.objects.all()


# ------------------------------------------------------------
# Doctor Notes
# ------------------------------------------------------------


@extend_schema(tags=["Doctor Notes"])
class ListMedicalNotesView(ListAPIView, CreateAPIView):
    allowed_methods = ["GET", "POST"]
    serializer_class = MedicalNoteSerializer
    queryset = MedicalNote.objects.all()


@extend_schema(tags=["Doctor Notes"])
class DetailMedicalNoteView(RetrieveUpdateDestroyAPIView):
    allowed_methods = ["GET", "PUT", "DELETE"]
    serializer_class = MedicalNoteSerializer
    queryset = MedicalNote.objects.all()
