from django import forms
from .models import Project

# Form used to create painting projects
class ProjectForm(forms.ModelForm):

    status = forms.ChoiceField(choices=[
        ('Pending', 'Pending'),
        ('In Progress', 'In Progress'),
        ('Completed', 'Completed'),
        ('Cancelled', 'Cancelled'),
    ])

    class Meta:
        model = Project
        fields = ['name', 'customer_name', 'description', 'status']

        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }