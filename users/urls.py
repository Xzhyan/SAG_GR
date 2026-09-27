from django.urls import path

# views
from . import views

urlpatterns = [
    # Login e registro
    path('', views.user_login, name='user-login'),
    path('logout/', views.user_logout, name='user-logout'),

    # Perfil
    path('profile/', views.profile, name='profile'),
]
