from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class LoginLogoutTests(TestCase):
    """Login and logout for the site owner. There is no sign-up (build 07)."""

    def setUp(self):
        self.owner = User.objects.create_user('owner', password='a-long-test-password', is_staff=True)

    def test_no_sign_up_page(self):
        self.assertEqual(self.client.get('/users/register/').status_code, 404)
        self.assertEqual(self.client.get('/users/password_reset/').status_code, 404)
        login_page = self.client.get(reverse('users:login'))
        self.assertNotContains(login_page, 'Register')
        self.assertNotContains(login_page, 'Sign up')

    def test_login_page_loads(self):
        self.assertEqual(self.client.get(reverse('users:login')).status_code, 200)

    def test_wrong_password_shows_error(self):
        response = self.client.post(reverse('users:login'), {'username': 'owner', 'password': 'wrong'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Please enter a correct username and password')
        self.assertNotIn('_auth_user_id', self.client.session)

    def test_correct_password_logs_in(self):
        response = self.client.post(
            reverse('users:login'), {'username': 'owner', 'password': 'a-long-test-password'}
        )
        self.assertRedirects(response, reverse('portfolio:index'))
        self.assertIn('_auth_user_id', self.client.session)

    def test_get_does_not_log_out(self):
        self.client.force_login(self.owner)
        response = self.client.get(reverse('users:logout'))
        self.assertEqual(response.status_code, 405)
        self.assertIn('_auth_user_id', self.client.session)

    def test_post_logs_out(self):
        self.client.force_login(self.owner)
        response = self.client.post(reverse('users:logout'))
        self.assertRedirects(response, reverse('portfolio:index'))
        self.assertNotIn('_auth_user_id', self.client.session)
