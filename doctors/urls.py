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

urlpatterns = [
    path("doctors/", ListDoctorsView.as_view(), name="list_doctors"),
    path("doctors/<int:pk>/", DetailDoctorView.as_view(), name="detail_doctor"),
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
]
