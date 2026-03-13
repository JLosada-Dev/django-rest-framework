# ============================================================
# URLs activas — Enfoque 2: ViewSet + DefaultRouter
# Documentación: https://www.django-rest-framework.org/api-guide/routers/
#
# El DefaultRouter registra cada ViewSet y genera automáticamente
# las siguientes rutas para cada recurso:
#
#   GET    /recurso/        → list            (listar todos)
#   POST   /recurso/        → create          (crear nuevo)
#   GET    /recurso/{id}/   → retrieve        (obtener uno por ID)
#   PUT    /recurso/{id}/   → update          (actualizar completo)
#   PATCH  /recurso/{id}/   → partial_update  (actualizar campos puntuales)
#   DELETE /recurso/{id}/   → destroy         (eliminar)
#
# Ventaja sobre Generic Views: una sola línea por recurso (router.register).
# PATCH (partial_update) está disponible automáticamente.
#
# Para el enfoque alternativo con path() manuales ver: urls_generics.py
# ============================================================

from rest_framework.routers import DefaultRouter

from .viewsets import (
    DoctorViewSet,
    DepartmentViewSet,
    DoctorAvailabilityViewSet,
    MedicalNoteViewSet,
)

router = DefaultRouter()
router.register("doctors", DoctorViewSet, basename="doctor")
router.register("departments", DepartmentViewSet, basename="department")
router.register(
    "doctor-availabilities", DoctorAvailabilityViewSet, basename="doctor-availability"
)
router.register("doctor-notes", MedicalNoteViewSet, basename="doctor-note")

urlpatterns = router.urls
