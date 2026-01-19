from django.core.management.base import BaseCommand
from news.models import NewsEnglish, NewsHindi

class Command(BaseCommand):
    help = "Delete all English and Hindi news records"

    def handle(self, *args, **kwargs):
        en_count = NewsEnglish.objects.count()
        hi_count = NewsHindi.objects.count()

        NewsEnglish.objects.all().delete()
        NewsHindi.objects.all().delete()

        self.stdout.write(
            self.style.SUCCESS(
                f"Deleted {en_count} English and {hi_count} Hindi articles"
            )
        )
