from django.test import TestCase, Client
from contact.models import ContactFormSubmission


class ContactFormTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_submit_contact_form_success(self):
        data = {
            "name": "Jane Resident",
            "email": "jane@example.com",
            "phone": "+923001234567",
            "subject": "Community Demo Request",
            "message": "I would like to schedule a product walkthrough for our housing society.",
        }
        response = self.client.post("/submit-contact/", data=data)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json().get("status"), "success")
        self.assertTrue(
            ContactFormSubmission.objects.filter(email="jane@example.com").exists()
        )

    def test_submit_contact_form_missing_required_fields(self):
        data = {
            "name": "Jane Resident",
            "email": "",
            "phone": "",
            "subject": "",
            "message": "",
        }
        response = self.client.post("/submit-contact/", data=data)
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json().get("status"), "error")
