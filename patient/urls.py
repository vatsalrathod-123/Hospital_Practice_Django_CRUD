from django.contrib import admin
from django.urls import path

from . import views

urlpatterns = [
    path("admin/",admin.site.urls),
    path("login/", views.lofin_view, name="login"),
    path("patients/", views.patient_list, name="patient_list"),
    path("add_patient/", views.add_patient, name="add_patient"),
    path("update_patient/<int:id>/",views.update_patient, name="update_patient"),
    path("delete_patient/<int:id>/", views.delete_patient, name="delete_patient"),
    path("logout/", views.logout_view, name="logout"),
]
