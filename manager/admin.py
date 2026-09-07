from django.contrib import admin
from .models import (
    Organization,
    Department,
    MemberRole,
    Function,
    Member,
    Process,
    ProcessStep,
    AuditLog
)


admin.site.register(Organization)
admin.site.register(Department)
admin.site.register(MemberRole)
admin.site.register(Function)
admin.site.register(Member)
admin.site.register(Process)
admin.site.register(ProcessStep)
admin.site.register(AuditLog)

