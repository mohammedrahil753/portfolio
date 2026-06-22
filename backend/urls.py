from django.urls import path
from backend import views

urlpatterns = [
    # Auth
    path('login/',    views.login_view,    name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/',   views.logout_view,   name='logout'),

    # Dashboard
    path('dashboard/',   views.dashboard_view,       name='dashboard'),
    path('about/',       views.about_view,            name='about'),
    path('skills/',      views.skills_view,           name='skills'),
    path('experience/',  views.experience_view,       name='experience'),
    path('projects/',    views.projects_view,         name='projects'),
    path('education/',   views.education_view,        name='education'),
    path('resume/',      views.resume_view,           name='resume'),
    path('messages/',    views.contactsletstalk_view, name='contactsletstalk'),
]
