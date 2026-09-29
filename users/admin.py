from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.forms import UserCreationForm

# models
from .models import CustomUser, AccessRequest


class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = ("username", "role")


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):

    add_form = CustomUserCreationForm

    list_display = (
        "username",
        "role",
        "is_active",
        "is_staff",
    )

    fieldsets = (
        (None, {
            "fields": (
                "username",
                "password",
            )
        }),

        ("Informações", {
            "fields": (
                "role",
            )
        }),

        ("Permissões", {
            "fields": (
                "is_active",
                "is_staff",
                "groups",
                "user_permissions",
            )
        }),
    )

    add_fieldsets = (
        (None, {
            "fields": (
                "username",
                "role",
                "password1",
                "password2",
            )
        }),
    )

admin.site.register(AccessRequest)