from django.contrib import admin
from django.urls import path
# imports dashboard
from core import views

urlpatterns = [
    path ('admin/', admin.site.urls), # admin interface
    path('', views.dashboard, name='dashboard'), # displays dashboard
    path('create_project/', views.create_project, name='create_project'), # create project form
    path('edit_project/<int:pk>/', views.edit_project, name='edit_project'),
    path('delete_project/<int:pk>/', views.delete_project, name='delete_project'),
]