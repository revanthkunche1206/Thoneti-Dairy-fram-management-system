from django.test import SimpleTestCase
from django.test import RequestFactory
from types import SimpleNamespace

from Thoneti.views import LoginPageView


class PublicPageTests(SimpleTestCase):
    def test_home_page_is_public_root(self):
        response = self.client.get('/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'About Thoneti')
        self.assertContains(response, 'href="/login/"')

    def test_existing_login_page_is_available_at_login_url(self):
        response = self.client.get('/login/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Select Role')
        self.assertIn('csrftoken', response.cookies)

    def test_authenticated_user_opening_login_is_sent_to_their_dashboard(self):
        request = RequestFactory().get('/login/')
        request.user = SimpleNamespace(is_authenticated=True, role='manager')

        response = LoginPageView.as_view()(request)

        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, '/manager/')
