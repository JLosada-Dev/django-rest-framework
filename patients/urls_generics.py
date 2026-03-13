# ============================================================
# URLs alternativas — Enfoque 1: Generic Class-Based Views
# Documentación: https://www.django-rest-framework.org/api-guide/generic-views/
#
# Este archivo NO está incluido en el proyecto activo.
# El proyecto usa urls.py con DefaultRouter + ViewSets.
#
# Para activar este enfoque en lugar del router:
#   En doctor_app/urls.py cambiar:
#     path("api/v1/", include("patients.urls"))
#   por:
#     path("api/v1/", include("patients.urls_generics"))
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
    ListPatientsView,
    DetailPatientView,
    ListInsurancesView,
    DetailInsuranceView,
    ListMedicalRecordsView,
    DetailMedicalRecordView,
)

urlpatterns = [
    # Patients
    path("patients/", ListPatientsView.as_view(), name="list_patients"),
    path("patients/<int:pk>/", DetailPatientView.as_view(), name="detail_patient"),
    # Insurances
    path("insurances/", ListInsurancesView.as_view(), name="list_insurances"),
    path(
        "insurances/<int:pk>/", DetailInsuranceView.as_view(), name="detail_insurance"
    ),
    # Medical Records
    path(
        "medical-records/",
        ListMedicalRecordsView.as_view(),
        name="list_medical_records",
    ),
    path(
        "medical-records/<int:pk>/",
        DetailMedicalRecordView.as_view(),
        name="detail_medical_record",
    ),
]
