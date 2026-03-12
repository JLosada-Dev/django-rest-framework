from django.urls import path
from .views import (
    ListAppointmentsView,
    DetailAppointmentView,
    ListMedicalNotesView,
    DetailMedicalNoteView,
)

urlpatterns = [
    path("appointments/", ListAppointmentsView.as_view(), name="list_appointments"),
    path(
        "appointments/<int:pk>/",
        DetailAppointmentView.as_view(),
        name="detail_appointment",
    ),
    path(
        "appointment-notes/",
        ListMedicalNotesView.as_view(),
        name="list_appointment_notes",
    ),
    path(
        "appointment-notes/<int:pk>/",
        DetailMedicalNoteView.as_view(),
        name="detail_appointment_note",
    ),
]
