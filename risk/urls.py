from django.urls import path

# views
from . import views

urlpatterns = [
    path('', views.list_risk, name='list-risk'),
]
