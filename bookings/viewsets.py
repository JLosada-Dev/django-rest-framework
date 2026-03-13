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

from .models import Appointment, MedicalNote
from .serializers import AppointmentSerializer, MedicalNoteSerializer


@extend_schema_view(
    list=extend_schema(tags=["Appointments"]),
    create=extend_schema(tags=["Appointments"]),
    retrieve=extend_schema(tags=["Appointments"]),
    update=extend_schema(tags=["Appointments"]),
    partial_update=extend_schema(tags=["Appointments"]),
    destroy=extend_schema(tags=["Appointments"]),
)
class AppointmentViewSet(ModelViewSet):
    serializer_class = AppointmentSerializer
    queryset = Appointment.objects.all()


@extend_schema_view(
    list=extend_schema(tags=["Appointment Notes"]),
    create=extend_schema(tags=["Appointment Notes"]),
    retrieve=extend_schema(tags=["Appointment Notes"]),
    update=extend_schema(tags=["Appointment Notes"]),
    partial_update=extend_schema(tags=["Appointment Notes"]),
    destroy=extend_schema(tags=["Appointment Notes"]),
)
class MedicalNoteViewSet(ModelViewSet):
    serializer_class = MedicalNoteSerializer
    queryset = MedicalNote.objects.all()
