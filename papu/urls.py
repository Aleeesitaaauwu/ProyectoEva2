from django.contrib import admin
from django.urls import path
from . import views


urlpatterns = [
    path('admin/', admin.site.urls, name="admin"),
    path("",views.principal, name='principal'),
    path("detalles/<int:id>/", views.detalles, name="detalles"),
    path("categorias/<str:cat>/", views.categorias, name='categorias'),
    path("biblioteca/", views.biblioteca, name='biblioteca')





]