from django.urls import path

# views
from . import views

urlpatterns = [
    path('', views.user_login, name='user-login'),
    path('logout/', views.user_logout, name='user-logout'),
    # path('register/', views.user_register, name='user-register'),
]
