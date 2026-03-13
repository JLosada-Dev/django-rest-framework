# ============================================================
# URLs alternativas — Enfoque 1: Generic Class-Based Views
# Documentación: https://www.django-rest-framework.org/api-guide/generic-views/
#
# Este archivo NO está incluido en el proyecto activo.
# El proyecto usa urls.py con DefaultRouter + ViewSets.
#
# Para activar este enfoque en lugar del router:
#   En doctor_app/urls.py cambiar:
#     path("api/v1/", include("doctors.urls"))
#   por:
#     path("api/v1/", include("doctors.urls_generics"))
#
# Patrón de URLs:
#   Cada recurso necesita DOS rutas definidas manualmente:
#     path("recurso/")          → ListXxxView   (GET listar + POST crear)
#     path("recurso/<int:pk>/") → DetailXxxView (GET detalle + PUT actualizar + DELETE eliminar)
#
# Nota: PATCH (actualización parcial) no está disponible en este enfoque.
# Para verlo disponible ver: urls.py (router + ViewSets).
# ============================================================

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
    # Doctors
    path("doctors/", ListDoctorsView.as_view(), name="list_doctors"),
    path("doctors/<int:pk>/", DetailDoctorView.as_view(), name="detail_doctor"),
    # Departments
    path("departments/", ListDepartmentsView.as_view(), name="list_departments"),
    path(
        "departments/<int:pk>/",
        DetailDepartmentView.as_view(),
        name="detail_department",
    ),
    # Doctor Availabilities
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
    # Doctor Notes
    path("doctor-notes/", ListMedicalNotesView.as_view(), name="list_doctor_notes"),
    path(
        "doctor-notes/<int:pk>/",
        DetailMedicalNoteView.as_view(),
        name="detail_doctor_note",
    ),
]
