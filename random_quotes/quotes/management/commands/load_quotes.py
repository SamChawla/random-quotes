import json
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError
from django.db import IntegrityError

from quotes.models import Quote

DATA_FILE = Path(__file__).resolve().parents[2] / 'data' / 'quotes.json'


class Command(BaseCommand):
    help = 'Load quotes from the local JSON seed file into the database'

    @staticmethod
    def normalize_quote_text(value):
        return ' '.join((value or '').strip().split())

    @staticmethod
    def normalize_quote_by(value):
        normalized = ' '.join((value or '').strip().split())
        return normalized or 'Unknown'

    def handle(self, *args, **options):
        self.stdout.write(f'Loading quotes from {DATA_FILE} ...')

        try:
            with DATA_FILE.open(encoding='utf-8-sig') as source:
                quotes = json.load(source)
        except FileNotFoundError as exc:
            raise CommandError(f'Quotes data file not found: {exc.filename}') from exc
        except json.JSONDecodeError as exc:
            raise CommandError(f'Quotes data file is not valid JSON: {exc}') from exc
        except Exception as exc:
            raise CommandError(f'Failed to load quotes: {exc}') from exc

        self.stdout.write(f'Retrieved {len(quotes)} quotes.')

        added = 0
        skipped = 0
        seen_in_file = set()
        for item in quotes:
            quote_text = self.normalize_quote_text(item.get('quote_text'))
            quote_by = self.normalize_quote_by(item.get('quote_by'))

            if not quote_text:
                skipped += 1
                continue

            quote_text = quote_text[:300]
            quote_by = quote_by[:100]

            if quote_text in seen_in_file:
                skipped += 1
                continue

            seen_in_file.add(quote_text)

            if Quote.objects.filter(quote_text=quote_text).exists():
                skipped += 1
                continue

            try:
                Quote.objects.create(
                    quote_text=quote_text,
                    quote_by=quote_by,
                )
                added += 1
            except IntegrityError:
                # Preserve idempotency if another process inserts the same quote concurrently.
                skipped += 1

        self.stdout.write(self.style.SUCCESS(
            f'Done. Added: {added}  |  Duplicates skipped: {skipped}'
        ))
