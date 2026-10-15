from django.conf import settings
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpRequest, HttpResponse, FileResponse
from django.contrib import messages
from django.template.loader import render_to_string
from django.core.exceptions import PermissionDenied
from django.contrib.auth.decorators import login_required

# pdf
from xhtml2pdf import pisa

# tratamento do upload
from pathlib import Path
from django.core.files.storage import default_storage

# models
from .models import Document
from manager.models import Department, Process, ProcessStep, Member, AuditLog
from risk.models import Risk

# forms
from .forms import RelatoryForm


@login_required
def documents(request: HttpRequest) -> HttpResponse:
    """Tela de documentos"""

    # permissões
    perm_list: list = [
        'document.add_document',
        'document.change_document',
        'document.delete_document',
        'document.view_document'
    ]

    if not all(request.user.has_perm(perm) for perm in perm_list):
        raise PermissionDenied()

    try: # verifica se o usuário tem departamento vinculado
        department = Department.objects.get(manager=request.user)

    except Department.DoesNotExist:
        messages.info(request, "Seu usuário não esta vinculado a uma Seção")
        return redirect('profile')

    # Departamento do usuário
    department = Department.objects.get(manager=request.user)

    if request.method == 'POST':
        upload_file = request.FILES.get("file_input")

        # lista de arquivos aceitos
        formats = ['pdf', 'txt', 'doc', 'docx', 'odt', 'rtf', 'md', 'tex', 'csv', '.xlsx', '.xls', '.xlsm', '.xlsb', '.xltx', '.xltm', '.ods', '.ots', '.csv', '.tsv', '.fods']

        if upload_file:
            # extensão do arquivo
            extension = Path(upload_file.name).suffix.lower().strip('.')

            if extension not in formats:
                messages.error(request, f'Arquivos "{extension}" não são permitidos!')
                return redirect('documents') 

            file_path = f"users/{request.user.username}/{upload_file.name}"

            document = Document(
                user = request.user,
                department = department,
                name = upload_file.name
            )
            document.file.save(file_path, upload_file) # salva o arquivo no banco e no archives

            AuditLog.objects.create(
                modified_by=request.user,
                action=AuditLog.Action.CREATE,
                model_name=Document.__name__,
                object_id=document.id,
                changes={
                    'user': str(document.user),
                    'name': str(document.name)
                }
            )

            messages.success(request, "O arquivo foi enviado com sucesso!")
            return redirect('documents')

        else:
            messages.error(request, "Nenhum arquivo foi selecionado!")

    docs = Document.objects.filter(department=department)

    form = RelatoryForm()

    context = {
        'docs': docs,
        'form': form
    }

    return render(request, 'document/documents.html', context)


@login_required
def download_doc(request: HttpRequest, id: int) -> FileResponse:
    """Download de documentp"""

    # permissões
    perm_list: list = [
        'document.view_document'
    ]

    if not all(request.user.has_perm(perm) for perm in perm_list):
        raise PermissionDenied()

    doc = get_object_or_404(Document, id=id)

    try:
        doc.file.open('rb')

    except FileNotFoundError:
        messages.error(request, "O documento não foi encontrado!")
        return redirect('documents')

    return FileResponse(
        doc.file,
        as_attachment=True,
        filename=doc.name
    )


@login_required
def delete_doc(request: HttpRequest, id: int) -> HttpResponse:
    """Deletar documento"""

    # permissões
    perm_list: list = [
        'document.delete_document'
    ]

    if not all(request.user.has_perm(perm) for perm in perm_list):
        raise PermissionDenied()

    document = get_object_or_404(Document, id=id)

    try:
        document.file.delete(save=False)

        AuditLog.objects.create(
            modified_by=request.user,
            action=AuditLog.Action.DELETE,
            model_name=Document.__name__,
            object_id=document.id,
            changes={
                'user': str(document.user.username),
                'name': str(document.name)
            }
        )

        document.delete()

        messages.success(request, "Documento deletado com sucesso!")
        return redirect('documents')

    except Exception:
        messages.error(request, "Erro ao deletar o documento!")
    
    return redirect('documents')


@login_required
def generate(request: HttpRequest) -> FileResponse:
    """Gera o relatório"""

    # permissões
    perm_list: list = [
        'document.view_document'
    ]

    if not all(request.user.has_perm(perm) for perm in perm_list):
        raise PermissionDenied()

    # inicialziação dar vars para evitar problema
    department = None
    members = None
    processes = None
    show_steps = None

    form = RelatoryForm(request.POST) # obtem os dados do form

    if form.is_valid():
        if form.cleaned_data['department']:
            department = Department.objects.filter(manager=request.user).first()

        if form.cleaned_data['members']:
            members = Member.objects.filter(department__manager=request.user)

        if form.cleaned_data['processes']:
            processes = (
                Process.objects
                .filter(department__manager=request.user)
                .prefetch_related('steps')
            )

            if form.cleaned_data['steps']:
                show_steps = True

        else:
            messages.error(request, "Você precisa selecionar no minímo um filtro!")
            return redirect('documents')

        context = {
            'department': department,
            'members': members,
            'processes': processes,
            'show_steps': show_steps
        }

        html = render_to_string(
            'document/relatory.html',
            context,
            request=request
        )

        response = HttpResponse(
            content_type="application/pdf"
        )

        response["Content-Disposition"] = (
            'attachment; filename="relatorio.pdf"'
        )

        pisa.CreatePDF(
            html,
            dest=response,
        )

        return response

    else:
        messages.error(request, "Um erro inesperado aconteceu!")
        return redirect('documents')
