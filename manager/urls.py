from django.urls import path

# views
from . import views

urlpatterns = [
    path('', views.general_vision, name='general-vision'),
    path('department/', views.department, name='department'),

    # Processos
    path('process/create', views.create_process, name='create-process'),

    # Membros
    path('members/create', views.create_member, name='create-member'),
]
