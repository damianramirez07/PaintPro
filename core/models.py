from django.db import models

# Painting project info is stored here
class Project(models.Model):
    name = models.CharField(max_length=50) # name of the project
    customer_name = models.CharField(max_length=50) # Customer associated to project
    description = models.TextField(blank=True) # optional description of the project
    status = models.CharField(max_length=50, default='Pending') # project status

    def __str__(self):
        return self.name

    
# Customer information
class Customer(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    address = models.CharField(max_length=250, blank=True)

    def __str__(self):
        return self.name

# Crew member information
class CrewMember(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20, blank=True)
    role = models.CharField(max_length=50)
    active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


# Painting project estimates
class Estimate(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    labor_cost = models.DecimalField(max_digits=10, decimal_places=2)
    material_cost = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=50, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def total(self):
        return self.labor_cost + self.material_cost

    def __str__(self):
        return self.project.name