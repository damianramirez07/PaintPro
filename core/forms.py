from django import forms
from .models import Project

# Form used to create painting projects
class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['name', 'customer_name', 'description', 'status']
