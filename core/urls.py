from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("__reload__/", include("django_browser_reload.urls")),
    path('', include('users.urls')),
    path('admin/', admin.site.urls),
    path('manager/', include('manager.urls')),
    path('risk/', include('risk.urls')),
    path('document/', include('document.urls'))
]
