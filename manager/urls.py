from django.urls import path

# views
from . import views

urlpatterns = [
    path('', views.general_vision, name='general-vision'),
    path('department/', views.department, name='department'),

    # Processos
    path('process/list/', views.list_process, name='list-process'),
    path('process/create', views.create_process, name='create-process'),
    path('process/steps/<int:id>/', views.steps, name='steps'),
    path('process/steps/create/<int:id>/', views.create_step, name='create-step'),

    # Membros
    path('members/create', views.create_member, name='create-member'),
]
