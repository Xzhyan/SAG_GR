from django.urls import path

# views
from .views import admin_view, general, department, member, process, step, assignment

urlpatterns = [
    # General
    path('', general.general_vision, name='general-vision'),
    path('full/department/<int:id>/', general.full_vision, name='full-vision'),
    path('full/process/<int:id>/', general.process_vision, name='process-vision'),
    path('full/risk/<int:id>/', general.risk_vision, name='risk-vision'),

    # Admin
    path('admin/', admin_view.admin_page, name='admin-page'),
    path('admin/organization', admin_view.organization_page, name='organization-page'),
    path('admin/organization/change/<int:id>/', admin_view.change_organization, name='change-organization'),

    # Admin/User
    path('admin/change/user/<int:id>/', admin_view.change_user, name='change-user'),
    path('admin/delete/user/<int:id>/', admin_view.delete_user, name='delete-user'),
    path('access/authorize/<int:id>/', admin_view.access_authorize, name='access-authorize'),
    path('access/deny/<int:id>/', admin_view.access_deny, name='access-deny'),

    # Admin/Department
    path('admin/departments/', admin_view.department_page, name='department-page'),

    # Admin/Risks
    path('admin/risks/', admin_view.risk_page, name='risk-page'),
    path('admin/risks/change/<int:id>/', admin_view.change_source_risk, name='change-source-risk'),
    path('admin/risks/delete/<int:id>/', admin_view.delete_source_risk, name='delete-source-risk'),

    # Admin/Functions
    path('admin/functions/', admin_view.function_page, name='function-page'),
    path('admin/functions/change/<int:id>/', admin_view.change_function, name='change-function'),
    path('admin/functions/delete/<int:id>/', admin_view.delete_function, name='delete-function'),

    # Admin/Roles
    path('admin/roles/', admin_view.member_role_page, name='member-role-page'),
    path('admin/roles/change/<int:id>/', admin_view.change_member_role, name='change-member-role'),
    path('admin/roles/delete/<int:id>/', admin_view.delete_member_role, name='delete-member-role'),

    # Department
    path('department/', department.department, name='department'),
    path('department/change/<int:id>/', department.change_department, name='change-department'),
    path('department/delete/<int:id>/', department.delete_department, name='delete-department'),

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

    # Assignment
    path('assignments/', assignment.list_assignments, name='list-assignment'),
    path('assignments/update/<int:id>/', assignment.update_assignment, name='update-assignment'),
    path('assignments/delete/<int:id>/', assignment.delete_assignment, name='delete-assignment'),
]

