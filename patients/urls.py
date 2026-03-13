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
    PatientViewSet,
    InsuranceViewSet,
    MedicalRecordViewSet,
)

router = DefaultRouter()
router.register("patients", PatientViewSet, basename="patient")
router.register("insurances", InsuranceViewSet, basename="insurance")
router.register("medical-records", MedicalRecordViewSet, basename="medical-record")

urlpatterns = router.urls
