from django.urls import path
from . import views

urlpatterns = [
    path("patients/", views.list_patients, name="list_patients"),
]
