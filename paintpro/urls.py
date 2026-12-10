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
    path('customers/', views.customers, name='customers'),
    path('customers/create/', views.create_customer, name='create_customer'),
    path('customers/edit/<int:pk>/', views.edit_customer, name='edit_customer'),
    path('customers/delete/<int:pk>/', views.delete_customer, name='delete_customer'),
    path('crew/', views.crew, name='crew'),
    path('crew/add/', views.manage_crew, name='add_crew'),
    path('crew/edit/<int:pk>/', views.manage_crew, name='edit_crew'),

    path('estimates/', views.estimates, name='estimates'),
    path('estimates/create/', views.manage_estimate, name='create_estimate'),
    path('estimates/edit/<int:pk>/', views.manage_estimate, name='edit_estimate'),
]