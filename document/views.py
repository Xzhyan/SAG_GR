from django.conf import settings
from django.shortcuts import render, redirect
from django.http import HttpRequest, HttpResponse
from django.contrib import messages

# tratamento do upload
from pathlib import Path
from django.core.files.storage import default_storage

# models
from .models import Document
from manager.models import Department


def documents(request: HttpRequest) -> HttpResponse:
    """Tela de documentos"""

    if request.method == 'POST':
        upload_file = request.FILES.get("file_input")

        # lista de arquivos aceitos
        formats = ['pdf', 'txt']

        if upload_file:
            # extensão do arquivo
            extension = Path(upload_file.name).suffix.lower().strip('.')

            if extension not in formats:
                messages.error(request, f'Arquivos "{extension}" não são permitidos!')
                return redirect('documents') 

            file_path = f"users/{request.user.username}/{upload_file.name}"

            department = Department.objects.get(manager=request.user)

            document = Document(
                user = request.user,
                department = department,
                name = upload_file.name
            )
            document.file.save(file_path, upload_file) # salva o arquivo no banco e no archives

            messages.success(request, "O arquivo foi enviado com sucesso!")
            return redirect('documents')

        else:
            messages.error(request, "Nenhum arquivo foi enviado!")

    return render(request, 'document/documents.html')
