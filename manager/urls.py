from django.urls import path

# views
from .views import general, department, member, process, step

urlpatterns = [
    # General
    path('', general.general_vision, name='general-vision'),
    path('full/<int:id>/', general.full_vision, name='full-vision'),

    # Department
    path('department/', department.department, name='department'),

    # Membros
    path('members/list/', member.list_member, name='list-member'),
    path('members/update/<int:id>', member.update_member, name='update-member'),
    path('members/delete/<int:id>', member.delete_member, name='delete-member'),

    # Processos
    path('process/list/', process.list_process, name='list-process'),
    path('process/update/<int:id>/', process.update_process, name='update-process'),
    path('process/delete/<int:id>/', process.delete_process, name='delete-process'),

    # Processos/Etapas
    path('process/steps/<int:id>/', step.steps, name='steps'),
    path('process/steps/<int:process_id>/update/<int:step_id>/', step.update_step, name='update-step'),
    path('process/steps/<int:process_id>/delete/<int:step_id>/', step.delete_step, name='delete-step'),
]

