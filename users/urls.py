"""Defines URL patterns for users: login and logout only. No sign-up and no password reset."""
from django.contrib.auth import views as auth_views
from django.urls import path

app_name = 'users'
urlpatterns = [
    # Django's built-in login page, using my registration/login.html template.
    path('login/', auth_views.LoginView.as_view(), name='login'),
    # Django's built-in logout. It only accepts POST, so a plain link can't log anyone out.
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]
