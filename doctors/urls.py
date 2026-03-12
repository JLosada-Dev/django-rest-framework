from django.urls import path
from .views import (
    ListDoctorsView,
    DetailDoctorView,
    ListDepartmentsView,
    DetailDepartmentView,
    ListDoctorAvailabilitiesView,
    DetailDoctorAvailabilityView,
    ListMedicalNotesView,
    DetailMedicalNoteView,
)

from rest_framework.routers import DefaultRouter
from .viewsets import DoctorViewSet

router = DefaultRouter()
router.register("doctors", DoctorViewSet, basename="doctor")


urlpatterns = [
    path("departments/", ListDepartmentsView.as_view(), name="list_departments"),
    path(
        "departments/<int:pk>/",
        DetailDepartmentView.as_view(),
        name="detail_department",
    ),
    path(
        "doctor-availabilities/",
        ListDoctorAvailabilitiesView.as_view(),
        name="list_doctor_availabilities",
    ),
    path(
        "doctor-availabilities/<int:pk>/",
        DetailDoctorAvailabilityView.as_view(),
        name="detail_doctor_availability",
    ),
    path("doctor-notes/", ListMedicalNotesView.as_view(), name="list_doctor_notes"),
    path(
        "doctor-notes/<int:pk>/",
        DetailMedicalNoteView.as_view(),
        name="detail_doctor_note",
    ),
] + router.urls
