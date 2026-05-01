from django.http import JsonResponse
from django.views import View
from django.shortcuts import render
from quotes.models import Quote


class QuoteView(View):
    def get(self, request, *args, **kwargs):
        quote = Quote.objects.order_by("?").first()
        quote_count = Quote.objects.count()
        return render(
            request,
            "quotes/quotes.html",
            context={
                "quote": quote,
                "quote_count": quote_count,
            },
        )


class RandomQuoteJsonView(View):
    def get(self, request, *args, **kwargs):
        quote = Quote.objects.order_by("?").first()
        if not quote:
            return JsonResponse({'error': 'No quotes found'}, status=404)
        return JsonResponse({'quote_text': quote.quote_text, 'quote_by': quote.quote_by})


quote_view = QuoteView.as_view()
random_quote_json_view = RandomQuoteJsonView.as_view()
