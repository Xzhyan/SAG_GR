from django.contrib import admin

# models
from .models import SourceRisk, Risk


admin.site.register(SourceRisk)
admin.site.register(Risk)
