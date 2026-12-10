from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from decimal import Decimal

from .models import Project, Customer, CrewMember, Estimate


class PaintProTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='TestPassword123!'
        )

        self.project = Project.objects.create(
            name='Interior Painting',
            customer_name='Test Customer',
            description='Living room painting',
            status='Pending'
        )

    # Authentication tests

    def test_valid_login(self):
        response = self.client.post(reverse('login'), {
            'username': 'testuser',
            'password': 'TestPassword123!'
        })
        self.assertRedirects(response, reverse('dashboard'))

    def test_invalid_login(self):
        response = self.client.post(reverse('login'), {
            'username': 'testuser',
            'password': 'wrongpassword'
        })
        self.assertEqual(response.status_code, 200)
        self.assertNotIn('_auth_user_id', self.client.session)

    def test_unauthenticated_access(self):
        pages = [
            'dashboard',
            'customers',
            'crew',
            'estimates',
            'create_project',
            'create_customer',
            'add_crew',
            'create_estimate'
        ]

        for page in pages:
            response = self.client.get(reverse(page))
            self.assertEqual(response.status_code, 302)
            self.assertIn('/login/', response.url)

    def test_authenticated_dashboard(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse('dashboard'))
        self.assertEqual(response.status_code, 200)

    # Project management tests

    def test_create_project(self):
        self.client.force_login(self.user)

        response = self.client.post(reverse('create_project'), {
            'name': 'Exterior Painting',
            'customer_name': 'Sample Customer',
            'description': 'Exterior walls',
            'status': 'Pending'
        })

        self.assertRedirects(response, reverse('dashboard'))
        self.assertTrue(
            Project.objects.filter(name='Exterior Painting').exists()
        )

    def test_invalid_project(self):
        self.client.force_login(self.user)
        count = Project.objects.count()

        response = self.client.post(reverse('create_project'), {
            'name': '',
            'customer_name': 'Sample Customer',
            'description': 'Invalid project',
            'status': 'Pending'
        })

        self.assertEqual(response.status_code, 200)
        self.assertEqual(Project.objects.count(), count)

    def test_edit_project(self):
        self.client.force_login(self.user)

        self.client.post(
            reverse('edit_project', args=[self.project.pk]),
            {
                'name': self.project.name,
                'customer_name': self.project.customer_name,
                'description': self.project.description,
                'status': 'Completed'
            }
        )

        self.project.refresh_from_db()
        self.assertEqual(self.project.status, 'Completed')

    def test_delete_project(self):
        self.client.force_login(self.user)

        self.client.post(
            reverse('delete_project', args=[self.project.pk])
        )

        self.assertFalse(
            Project.objects.filter(pk=self.project.pk).exists()
        )

    def test_unauthorized_delete(self):
        response = self.client.post(
            reverse('delete_project', args=[self.project.pk])
        )

        self.assertEqual(response.status_code, 302)
        self.assertTrue(
            Project.objects.filter(pk=self.project.pk).exists()
        )

    def test_get_does_not_delete_project(self):
        self.client.force_login(self.user)

        self.client.get(
            reverse('delete_project', args=[self.project.pk])
        )

        self.assertTrue(
            Project.objects.filter(pk=self.project.pk).exists()
        )

    # Customer management tests

    def test_create_customer(self):
        self.client.force_login(self.user)

        self.client.post(reverse('create_customer'), {
            'name': 'Sample Customer',
            'phone': '4025550100',
            'email': 'customer@example.com',
            'address': 'Sample Address'
        })

        self.assertTrue(
            Customer.objects.filter(name='Sample Customer').exists()
        )

    def test_invalid_customer_email(self):
        self.client.force_login(self.user)
        count = Customer.objects.count()

        self.client.post(reverse('create_customer'), {
            'name': 'Invalid Customer',
            'email': 'invalid-email'
        })

        self.assertEqual(Customer.objects.count(), count)

    # Crew management tests

    def test_create_crew_member(self):
        self.client.force_login(self.user)

        self.client.post(reverse('add_crew'), {
            'name': 'Sample Painter',
            'phone': '4025550101',
            'role': 'Painter',
            'active': True
        })

        self.assertTrue(
            CrewMember.objects.filter(name='Sample Painter').exists()
        )

    # Estimate tests

    def test_create_estimate(self):
        self.client.force_login(self.user)

        self.client.post(reverse('create_estimate'), {
            'project': self.project.pk,
            'labor_cost': '1500.00',
            'material_cost': '500.00',
            'status': 'Pending'
        })

        estimate = Estimate.objects.get(project=self.project)
        self.assertEqual(estimate.total, Decimal('2000.00'))

    def test_negative_estimate_rejected(self):
        self.client.force_login(self.user)
        count = Estimate.objects.count()

        self.client.post(reverse('create_estimate'), {
            'project': self.project.pk,
            'labor_cost': '-500.00',
            'material_cost': '100.00',
            'status': 'Pending'
        })

        self.assertEqual(Estimate.objects.count(), count)

    # Security tests

    def test_nonexistent_project(self):
        self.client.force_login(self.user)

        response = self.client.get(
            reverse('edit_project', args=[99999])
        )

        self.assertEqual(response.status_code, 404)

    def test_csrf_protection(self):
        from django.test import Client

        secure_client = Client(enforce_csrf_checks=True)
        secure_client.force_login(self.user)

        response = secure_client.post(
            reverse('delete_project', args=[self.project.pk])
        )

        self.assertEqual(response.status_code, 403)
        self.assertTrue(
            Project.objects.filter(pk=self.project.pk).exists()
        )