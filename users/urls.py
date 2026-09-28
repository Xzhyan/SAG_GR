from django.urls import path

# views
from . import views

urlpatterns = [
    # Home
    path('', views.home, name='home'),

    # Login, logout
    path('login/', views.user_login, name='user-login'),
    path('logout/', views.user_logout, name='user-logout'),

    # Profile
    path('profile/', views.profile, name='profile'),
]
