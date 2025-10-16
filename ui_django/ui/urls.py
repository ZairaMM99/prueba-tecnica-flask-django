from django.contrib import admin
from django.urls import path
from alumnos import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.lista, name="lista"),
    path("crear/", views.crear, name="crear"),
    path("editar/<int:eid>/", views.editar, name="editar"),
    path("borrar/<int:eid>/", views.borrar, name="borrar"),
]