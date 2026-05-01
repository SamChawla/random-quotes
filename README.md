# Random Quotes

A Django app for browsing thoughtful quotes in a calm, editorial-style interface. The homepage shows a random quote, lets you fetch another without a full reload, and supports copying the current quote to the clipboard.

![Random Quotes UI](docs/ui-screenshot.png)

## Features

- Curated local quote seed file in JSON format
- Random quote page with AJAX-powered refresh
- Copy-to-clipboard action for the current quote
- Duplicate-safe quote loading
- Admin support for managing quotes manually
- Django 5.2 project with a small JSON API

## Requirements

- Python 3.12+
- Django 5.2+

## Setup

### Using `uv` (recommended)

```bash
uv sync
uv run python random_quotes/manage.py migrate
uv run python random_quotes/manage.py load_quotes
uv run python random_quotes/manage.py runserver
```

### Using `pip`

```bash
pip install -e .
python random_quotes/manage.py migrate
python random_quotes/manage.py load_quotes
python random_quotes/manage.py runserver
```

Open `http://127.0.0.1:8000/` to view the app.

## Quote Data

Quotes are loaded from the local seed file at [random_quotes/quotes/data/quotes.json](random_quotes/quotes/data/quotes.json).

- The current seed contains `365` quotes
- The loader normalizes quote text before inserting
- Duplicate quotes are skipped during import
- `quote_text` is enforced as unique at the database level

Load the seed data with:

```bash
python random_quotes/manage.py load_quotes
```

Running the command again is safe. Existing quotes are skipped instead of duplicated.

## Admin

Create a superuser and manage quotes at `http://127.0.0.1:8000/admin/`:

```bash
python random_quotes/manage.py createsuperuser
```

## API

`GET /api/random-quote/` returns a random quote as JSON:

```json
{
  "quote_text": "Stay hungry, stay foolish.",
  "quote_by": "Steve Jobs"
}
```

If the database is empty, the endpoint returns:

```json
{
  "error": "No quotes found"
}
```

## Running Tests

```bash
python random_quotes/manage.py test quotes
```

## Project Notes

- The homepage UI lives in [random_quotes/quotes/templates/quotes/quotes.html](random_quotes/quotes/templates/quotes/quotes.html)
- Page styling lives in [random_quotes/static/frontend/css/quotes-page.css](random_quotes/static/frontend/css/quotes-page.css)
- Quote loading logic lives in [random_quotes/quotes/management/commands/load_quotes.py](random_quotes/quotes/management/commands/load_quotes.py)
