from django.urls import path
from quotes.views import quote_view, random_quote_json_view

urlpatterns = [
    path('', quote_view, name='quote_page'),
    path('api/random-quote/', random_quote_json_view, name='random_quote_json'),
]
