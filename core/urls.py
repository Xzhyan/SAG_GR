from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("__reload__/", include("django_browser_reload.urls")),
    path('admin/', admin.site.urls),
    path('users/', include('users.urls')),
    path('manager/', include('manager.urls')),
    path('risk/', include('risk.urls')),
]
