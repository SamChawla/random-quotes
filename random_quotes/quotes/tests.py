from django.test import TestCase
from django.urls import reverse
from django.db import IntegrityError

from quotes.models import Quote


class QuoteViewsTests(TestCase):
    def test_quote_page_renders_a_quote_and_count(self):
        Quote.objects.create(
            quote_text="Make it simple, but significant.",
            quote_by="Don Draper",
        )

        response = self.client.get(reverse("quote_page"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Make it simple, but significant.")
        self.assertContains(response, "1 loaded")

    def test_random_quote_json_returns_expected_fields(self):
        Quote.objects.create(
            quote_text="Stay hungry, stay foolish.",
            quote_by="Steve Jobs",
        )

        response = self.client.get(reverse("random_quote_json"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json(),
            {
                "quote_text": "Stay hungry, stay foolish.",
                "quote_by": "Steve Jobs",
            },
        )

    def test_random_quote_json_returns_404_when_no_quotes_exist(self):
        response = self.client.get(reverse("random_quote_json"))

        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.json(), {"error": "No quotes found"})

    def test_quote_text_must_be_unique(self):
        Quote.objects.create(
            quote_text="Duplicate me once.",
            quote_by="Author One",
        )

        with self.assertRaises(IntegrityError):
            Quote.objects.create(
                quote_text="Duplicate me once.",
                quote_by="Author Two",
            )
