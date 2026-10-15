from django.urls import path

# views
from . import views

urlpatterns = [
    path('process/risk/<int:id>/', views.process_risk, name='process-risk'),
    path('update/<int:id>/', views.update_risk, name='update-risk'),
    path('delete/<int:id>/', views.delete_risk, name='delete-risk'),
]
