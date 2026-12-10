from django import forms
from .models import Project, Customer, CrewMember, Estimate


# Painting project form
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


# Customer form
class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = ['name', 'phone', 'email', 'address']


# Crew member form
class CrewMemberForm(forms.ModelForm):
    class Meta:
        model = CrewMember
        fields = ['name', 'phone', 'role', 'active']


# Project estimate form
class EstimateForm(forms.ModelForm):
    status = forms.ChoiceField(choices=[
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
        ('Paid', 'Paid'),
    ])

    class Meta:
        model = Estimate
        fields = ['project', 'labor_cost', 'material_cost', 'status']

    def clean(self):
        cleaned_data = super().clean()

        for field in ['labor_cost', 'material_cost']:
            value = cleaned_data.get(field)

            if value is not None and value < 0:
                self.add_error(field, 'Cost cannot be negative.')

        return cleaned_data