from django.urls import path

# views
from . import views

urlpatterns = [
    # Arquivos
    path('', views.documents, name='documents'),
    path('download/<int:id>', views.download_doc, name='download-doc'),
    path('delete/<int:id>', views.delete_doc, name='delete-doc'),

    # Relatórios
    path('generate/', views.generate, name='generate')
]
