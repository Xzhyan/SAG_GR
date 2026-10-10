from django.urls import path

# views
from . import views

urlpatterns = [
    path('list/<int:id>/', views.list_risk, name='list-risk'),
    path('update/<int:id>/', views.update_risk, name='update-risk'),
    path('delete/<int:id>/', views.delete_risk, name='delete-risk'),
]
