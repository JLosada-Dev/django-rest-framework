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

from .models import Doctor, Department, DoctorAvailability, MedicalNote
from .serializers import (
    DoctorSerializer,
    DepartmentSerializer,
    DoctorAvailabilitySerializer,
    MedicalNoteSerializer,
)


@extend_schema_view(
    list=extend_schema(tags=["Doctors"]),
    create=extend_schema(tags=["Doctors"]),
    retrieve=extend_schema(tags=["Doctors"]),
    update=extend_schema(tags=["Doctors"]),
    partial_update=extend_schema(tags=["Doctors"]),
    destroy=extend_schema(tags=["Doctors"]),
)
class DoctorViewSet(ModelViewSet):
    serializer_class = DoctorSerializer
    queryset = Doctor.objects.all()

    @action(
        ["POST"],
        detail=True,
        url_path="set-on-vacation",
    )
    def set_on_vacation(self, request, pk):
        doctor = self.get_object()
        doctor.is_on_vacation = True
        doctor.save()
        return Response({"status": "Doctor set on vacation"})

    @action(
        ["POST"],
        detail=True,
        url_path="set-off-vacation",
    )
    def set_off_vacation(self, request, pk):
        doctor = self.get_object()
        doctor.is_on_vacation = False
        doctor.save()
        return Response({"status": "Doctor set off vacation"})


@extend_schema_view(
    list=extend_schema(tags=["Departments"]),
    create=extend_schema(tags=["Departments"]),
    retrieve=extend_schema(tags=["Departments"]),
    update=extend_schema(tags=["Departments"]),
    partial_update=extend_schema(tags=["Departments"]),
    destroy=extend_schema(tags=["Departments"]),
)
class DepartmentViewSet(ModelViewSet):
    serializer_class = DepartmentSerializer
    queryset = Department.objects.all()


@extend_schema_view(
    list=extend_schema(tags=["Doctor Availabilities"]),
    create=extend_schema(tags=["Doctor Availabilities"]),
    retrieve=extend_schema(tags=["Doctor Availabilities"]),
    update=extend_schema(tags=["Doctor Availabilities"]),
    partial_update=extend_schema(tags=["Doctor Availabilities"]),
    destroy=extend_schema(tags=["Doctor Availabilities"]),
)
class DoctorAvailabilityViewSet(ModelViewSet):
    serializer_class = DoctorAvailabilitySerializer
    queryset = DoctorAvailability.objects.all()


@extend_schema_view(
    list=extend_schema(tags=["Doctor Notes"]),
    create=extend_schema(tags=["Doctor Notes"]),
    retrieve=extend_schema(tags=["Doctor Notes"]),
    update=extend_schema(tags=["Doctor Notes"]),
    partial_update=extend_schema(tags=["Doctor Notes"]),
    destroy=extend_schema(tags=["Doctor Notes"]),
)
class MedicalNoteViewSet(ModelViewSet):
    serializer_class = MedicalNoteSerializer
    queryset = MedicalNote.objects.all()
