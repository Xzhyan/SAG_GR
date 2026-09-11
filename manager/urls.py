from django.urls import path

# views
from .views import general, department, member, process, step

urlpatterns = [
    path('', general.general_vision, name='general-vision'),
    path('department/', department.department, name='department'),

    # Membros
    path('members/create', member.create_member, name='create-member'),

    # Processos
    path('process/list/', process.list_process, name='list-process'),
    path('process/create', process.create_process, name='create-process'),
    path('process/update/<int:id>/', process.update_process, name='update-process'),
    path('process/delete/<int:id>/', process.delete_process, name='delete-process'),


    # Processos/Etapas
    path('process/steps/<int:id>/', step.steps, name='steps'),
    path('process/steps/create/<int:id>/', step.create_step, name='create-step'),
    path('process/steps/<int:process_id>/update/<int:step_id>/', step.update_step, name='update-step'),
    path('process/steps/<int:process_id>/delete/<int:step_id>/', step.delete_step, name='delete-step'),
]

