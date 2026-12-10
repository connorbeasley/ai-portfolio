"""Defines URL patterns for portfolio."""
from django.urls import path

from . import views

app_name = 'portfolio'
urlpatterns = [
    # Home page
    path('', views.index, name='index'),
    path('projects/', views.projects, name='projects'),
    path('projects/<slug:slug>/', views.project, name='project'),
    path('projects/<slug:slug>/edit/', views.edit_project, name='edit_project'),
    path('about/', views.about, name='about'),
    path('skills/', views.skills, name='skills'),
    path('resume/', views.resume, name='resume'),
    path('contact/', views.contact, name='contact'),
]
