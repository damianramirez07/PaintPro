from django.shortcuts import render, redirect, get_object_or_404
from .models import Project, Customer, CrewMember, Estimate
from .forms import ProjectForm, CustomerForm, CrewMemberForm, EstimateForm
from django.contrib.auth.decorators import login_required

@login_required
# Main Dashboard
def dashboard(request):
    projects = Project.objects.all() # Grab all the projects in the DB

    return render(request, 'core/dashboard.html', {
        'projects': projects,
        'total_projects': projects.count(),
        'pending_projects': projects.filter(status='Pending').count(),
        'active_projects': projects.filter(status='In Progress').count(),
        'completed_projects': projects.filter(status='Completed').count()

    })

@login_required
# Create a new painting project 
def create_project(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('dashboard')

    else:
        form = ProjectForm()

    return render(request, 'core/create_project.html', {
        'form': form
    })

@login_required
# Edit existing project
def edit_project(request, pk):
    project = get_object_or_404(Project, pk=pk)

    if request.method == 'POST':
        form = ProjectForm(request.POST, instance=project)

        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = ProjectForm(instance=project)

    return render(request, 'core/edit_project.html', {
        'form': form,
        'project': project
    })

@login_required
# Delete a project
def delete_project(request, pk):
    project = get_object_or_404(Project, pk=pk)

    if request.method == 'POST':
        project.delete()
        return redirect('dashboard')

    return render(request, 'core/delete_project.html', {
        'project': project
    })
@login_required
# Display all customers
def customers(request):
    customers = Customer.objects.all().order_by('name')

    return render(request, 'core/customers.html', {
        'customers': customers
    })

@login_required
# Create a customer
def create_customer(request):
    if request.method == 'POST':
        form = CustomerForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('customers')
    else:
        form = CustomerForm()

    return render(request, 'core/customer_form.html', {
        'form': form,
        'title': 'Create Customer'
    })

@login_required
# Edit a customer
def edit_customer(request, pk):
    customer = get_object_or_404(Customer, pk=pk)

    if request.method == 'POST':
        form = CustomerForm(request.POST, instance=customer)

        if form.is_valid():
            form.save()
            return redirect('customers')
    else:
        form = CustomerForm(instance=customer)

    return render(request, 'core/customer_form.html', {
        'form': form,
        'title': 'Edit Customer'
    })

@login_required
# Delete a customer
def delete_customer(request, pk):
    customer = get_object_or_404(Customer, pk=pk)

    if request.method == 'POST':
        customer.delete()
        return redirect('customers')

    return render(request, 'core/delete_customer.html', {
        'customer': customer
    })
@login_required
# Crew management
def crew(request):
    return render(request, 'core/crew.html', {
        'members': CrewMember.objects.all()
    })

@login_required
def manage_crew(request, pk=None):
    member = get_object_or_404(CrewMember, pk=pk) if pk else None

    form = CrewMemberForm(
        request.POST if request.method == 'POST' else None,
        instance=member
    )

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('crew')

    return render(request, 'core/manage_form.html', {
        'form': form,
        'title': 'Edit Crew Member' if member else 'Add Crew Member',
        'back_url': 'crew'
    })

@login_required
# Estimate management
def estimates(request):
    return render(request, 'core/estimates.html', {
        'estimates': Estimate.objects.select_related('project').all()
    })

@login_required
def manage_estimate(request, pk=None):
    estimate = get_object_or_404(Estimate, pk=pk) if pk else None

    form = EstimateForm(
        request.POST if request.method == 'POST' else None,
        instance=estimate
    )

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('estimates')

    return render(request, 'core/manage_form.html', {
        'form': form,
        'title': 'Edit Estimate' if estimate else 'Create Estimate',
        'back_url': 'estimates'
    })