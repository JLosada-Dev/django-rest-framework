# ============================================================
# URLs alternativas — Enfoque 1: Generic Class-Based Views
# Documentación: https://www.django-rest-framework.org/api-guide/generic-views/
#
# Este archivo NO está incluido en el proyecto activo.
# El proyecto usa urls.py con DefaultRouter + ViewSets.
#
# Para activar este enfoque en lugar del router:
#   En doctor_app/urls.py cambiar:
#     path("api/v1/", include("bookings.urls"))
#   por:
#     path("api/v1/", include("bookings.urls_generics"))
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
    ListAppointmentsView,
    DetailAppointmentView,
    ListMedicalNotesView,
    DetailMedicalNoteView,
)

urlpatterns = [
    # Appointments
    path("appointments/", ListAppointmentsView.as_view(), name="list_appointments"),
    path(
        "appointments/<int:pk>/",
        DetailAppointmentView.as_view(),
        name="detail_appointment",
    ),
    # Appointment Notes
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
