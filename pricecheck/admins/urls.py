from django.urls import path
from . import views

app_name = "admins"

urlpatterns = [
    path("dashboard/", views.admin_dashboard, name="admin_dashboard"),
    path("approve/<int:pk>/", views.approve_product, name="approve_product"),
    path("delete/<int:pk>/", views.delete_product, name="delete_product"),
]
