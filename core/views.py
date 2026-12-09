from django.shortcuts import render
from .models import Project
from .forms import ProjectForm

# Main Dashboard
def dashboard(request):
    projects = Project.objects.all() # Grab all the projects in the DB

    return render(request, 'core/dashboard.html', {
        'projects': projects 

    })


# Create a new painting project 
def create_project(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('/')

    else:
        form = ProjectForm()

    return render(request, 'core/create_project.html', {
        'form': form
    })

