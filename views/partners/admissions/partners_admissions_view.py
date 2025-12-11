# Importações padrão do Django
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q

# Importação de modelos e formulários da aplicação
from api.models.partners import Partners, PartnersAdmissions, PartnersStatus, AdmissionsStatus
from api.forms.partners import PartnersAdmissionsForm

# ==============================
# Criação de uma nova admissão
# ==============================
@login_required()
def PartnerAdmissionCreateView(request, partner_id):
    # Recupera o parceiro pelo ID, ou retorna 404 se não encontrado
    partner = get_object_or_404(Partners, pk=partner_id)

    # (Redundante, pois o decorator @login_required já cobre isso)
    if not request.user.is_authenticated:
        return redirect('login')

    if request.method == "POST":
        # Cria o formulário com dados da requisição e arquivos
        form = PartnersAdmissionsForm(request.POST, request.FILES)

        if form.is_valid():
            # Cria o objeto sem salvar no banco ainda
            admission = form.save(commit=False)
            admission.partner = partner       # Associa o parceiro à admissão
            admission.is_valid = False        # Define como inválida até aprovação manual
            admission.save()                  # Salva no banco de dados

            messages.success(request, 'Admissão cadastrada com sucesso!')
            return redirect('app:partner-detail', partner_id=partner.id)

        else:
            # Caso o formulário tenha erros, exibe no template
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")
    else:
        # Cria formulário vazio (GET)
        form = PartnersAdmissionsForm()

    return render(request, 'partner/admissions/partner_admission_form.html', {
        'form': form,
        'partner': partner
    })


# ==============================
# Lista de admissões de um parceiro específico
# ==============================
@login_required()
def PartnerAdmissionListView(request, partner_id):
    partner = get_object_or_404(Partners, pk=partner_id)
    # Recupera admissões associadas ao parceiro
    admissions = PartnersAdmissions.objects.filter(partner=partner)

    return render(request, 'partner/admissions/partner_admission.html', {
        'partner': partner,
        'admissions': admissions,
    })


# ==============================
# Visualização de uma admissão específica
# ==============================
@login_required()
def PartnerAdmissionDetailView(request, admissions):
    # Busca admissão pelo ID ou retorna 404
    admissions = get_object_or_404(PartnersAdmissions, pk=admissions)


    return render(request, 'partner/admissions/admission_view.html', {
        'admissions': admissions,
    })


# ==============================
# Atualização de uma admissão existente
# ==============================
@login_required()
def PartnerAdmissionUpdateView(request, admissions):
    # Recupera admissão existente
    admissions = get_object_or_404(PartnersAdmissions, pk=admissions)

    if request.method == 'POST':
        # Cria formulário com dados existentes + novos dados
        form = PartnersAdmissionsForm(request.POST, instance=admissions)
        if form.is_valid():
            form.save()                    # Salva alterações
            admissions.is_valid = False   # Redefine como inválida (pode ser para revisão)
            admissions.save()

            messages.success(request, 'A admissão foi atualizada com sucesso!')
            return redirect('app:partner-admission', partner_id=admissions.partner.pk)
        else:
            # Exibe mensagens de erro
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{error}")
    else:
        # Abre o formulário preenchido com dados existentes (GET)
        form = PartnersAdmissionsForm(instance=admissions)

    return render(request, 'partner/admissions/partner_admission_form_update.html', {
        'form': form,
        'admissions': admissions
    })

# ==============================
# Aprovação de uma admissão existente
# ==============================
@login_required()
def PartnerAdmissionActivate(request, admissions):
    # Recupera admissão existente
    admission = get_object_or_404(PartnersAdmissions, pk=admissions)

    admission.admission_status = get_object_or_404(AdmissionsStatus, status='Ativo')
    admission.save()

    partner = admission.partner

    partner.status = get_object_or_404(PartnersStatus, status = 'Ativo')
    partner.save()

    messages.success(request, "Admissão aprovada com sucesso!")
    return redirect('app:partner-detail', partner_id=admission.partner.pk)