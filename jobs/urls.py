from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', LoginView.as_view(template_name='jobs/login.html'),name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('test-api/', views.test_api_key, name='test_api'),
    path('test-jooble/', views.test_jooble_search, name='test_jooble'),
    path('job-preferences/', views.job_preferences, name='job_preferences'),
    path('apply/<int:job_id>/', views.apply_for_job, name='apply_for_job'),
    path('my-applications/', views.my_applications, name='my_applications'),
    path('my-profile/', views.my_profile, name='my_profile'),
    path('update-status/<int:application_id>/', views.update_application_status, name='update_application_status'),
]