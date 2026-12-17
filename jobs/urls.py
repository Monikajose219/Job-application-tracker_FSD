
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views


urlpatterns = [

    # CRUD URLs

    path('', views.dashboard, name='dashboard'),

    path('add/', views.add_job, name='add_job'),

    path('edit/<int:pk>/', views.edit_job, name='edit_job'),

    path('delete/<int:pk>/', views.delete_job, name='delete_job'),


    # Authentication URLs

    path('register/', views.register_user, name='register'),

    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='jobs/login.html',
            redirect_authenticated_user=True
        ),
        name='login'
    ),

    path(
        'logout/',
        auth_views.LogoutView.as_view(),
        name='logout'
    ),

]
