from django.test import SimpleTestCase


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
