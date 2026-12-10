from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views
from core import views

urlpatterns = [
    path('admin/', admin.site.urls),

    # Authentication
    path('login/', auth_views.LoginView.as_view(
        template_name='core/login.html'
    ), name='login'),

    path('logout/', auth_views.LogoutView.as_view(), name='logout'),

    # Dashboard and projects
    path('', views.dashboard, name='dashboard'),
    path('create_project/', views.create_project, name='create_project'),
    path('edit_project/<int:pk>/', views.edit_project, name='edit_project'),
    path('delete_project/<int:pk>/', views.delete_project, name='delete_project'),

    # Customers
    path('customers/', views.customers, name='customers'),
    path('customers/create/', views.create_customer, name='create_customer'),
    path('customers/edit/<int:pk>/', views.edit_customer, name='edit_customer'),
    path('customers/delete/<int:pk>/', views.delete_customer, name='delete_customer'),

    # Crew members
    path('crew/', views.crew, name='crew'),
    path('crew/add/', views.manage_crew, name='add_crew'),
    path('crew/edit/<int:pk>/', views.manage_crew, name='edit_crew'),

    # Estimates
    path('estimates/', views.estimates, name='estimates'),
    path('estimates/create/', views.manage_estimate, name='create_estimate'),
    path('estimates/edit/<int:pk>/', views.manage_estimate, name='edit_estimate'),
]