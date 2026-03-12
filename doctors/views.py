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
