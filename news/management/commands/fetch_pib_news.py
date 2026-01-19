from django.core.management.base import BaseCommand
from news.services.fetch_pib_news import get_pib_prids, fetch_pib_article
from news.models import NewsEnglish, NewsHindi


class Command(BaseCommand):
    help = "Fetch PIB news (English & Hindi) and store in DB"

    def handle(self, *args, **kwargs):
        self.fetch_english_news()
        self.fetch_hindi_news()

        self.stdout.write(self.style.SUCCESS("PIB news ingestion completed"))

    def fetch_english_news(self):
        self.stdout.write("Fetching ENGLISH PIB news...")

        prids = get_pib_prids(lan="En")

        for prid in prids:
            if NewsEnglish.objects.filter(prid=prid).exists():
                continue

            try:
                data = fetch_pib_article(prid)
                if not data["image_url"]:
                    self.stdout.write(f"[SKIP] No image for {prid}")
                    continue

                NewsEnglish.objects.create(
                    prid=prid,
                    title=data["title"],
                    content=data["content"],
                    image_url=data["image_url"],
                    date_raw=data["date_raw"],
                    url = data["url"],
                )

                self.stdout.write(f"[EN] Saved {prid}")

            except Exception as e:
                self.stderr.write(f"[EN] Failed {prid}: {e}")

    def fetch_hindi_news(self):
        self.stdout.write("Fetching HINDI PIB news...")

        prids = get_pib_prids(lan="Hi")

        for prid in prids:
            if NewsHindi.objects.filter(prid=prid).exists():
                continue

            try:
                data = fetch_pib_article(prid)
                if not data["image_url"]:
                    self.stdout.write(f"[SKIP] No image for {prid}")
                    continue

                NewsHindi.objects.create(
                    prid=prid,
                    title=data["title"],
                    content=data["content"],
                    image_url=data["image_url"],
                    date_raw=data["date_raw"],
                    url = data["url"],
                )

                self.stdout.write(f"[HI] Saved {prid}")

            except Exception as e:
                self.stderr.write(f"[HI] Failed {prid}: {e}")

