from django.urls import path
from frontend import views


urlpatterns = [
    path('', views.home, name='home'),
    path('download-resume/', views.download_resume, name='download_resume'),
]
