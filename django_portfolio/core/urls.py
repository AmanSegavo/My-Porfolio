from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('projects/', views.projects_list, name='projects'),
    path('arc-reasoning-lab/', views.arc_reasoning_lab, name='arc_lab'),
    path('cv/', views.cv_view, name='cv_view'),
    path('certifications/', views.certifications_list, name='certifications'),
    path('contact/', views.contact, name='contact'),
]