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
    path("patients/", ListPatientsView.as_view(), name="list_patients"),
    path("patients/<int:pk>/", DetailPatientView.as_view(), name="detail_patient"),
    path("insurances/", ListInsurancesView.as_view(), name="list_insurances"),
    path(
        "insurances/<int:pk>/", DetailInsuranceView.as_view(), name="detail_insurance"
    ),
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
