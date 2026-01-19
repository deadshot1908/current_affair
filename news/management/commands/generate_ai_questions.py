from django.core.management.base import BaseCommand
import os
from news.models import (
    NewsEnglish,
    NewsHindi,
    MCQ,
    OneWordQuestion
)
from news.services.ai_question_generator import (
    generate_mcqs,
    generate_subjectives
)
import json


class Command(BaseCommand):
    help = "Generate AI-based MCQs and One-Word questions for news articles"

    def handle(self, *args, **kwargs):
        self.process_english_news()
        self.process_hindi_news()

        self.stdout.write(self.style.SUCCESS("AI question generation completed"))

    def process_english_news(self):
        articles = NewsEnglish.objects.filter(has_questions=False)

        self.stdout.write(f"Processing {articles.count()} English articles")

        for article in articles:
            try:
                self.generate_for_article(
                    article=article,
                    language="en"
                )
                article.has_questions = True
                article.save()

            except Exception as e:
                self.stderr.write(
                    f"[EN] Failed for {article.prid}: {e}"
                )

    def process_hindi_news(self):
        articles = NewsHindi.objects.filter(has_questions=False)

        self.stdout.write(f"Processing {articles.count()} Hindi articles")

        for article in articles:
            try:
                self.generate_for_article(
                    article=article,
                    language="hi"
                )
                article.has_questions = True
                article.save()

            except Exception as e:
                self.stderr.write(
                    f"[HI] Failed for {article.prid}: {e}"
                )

    def generate_for_article(self, article, language):
        article_text = article.content[:4000]  # token safety

        # ---------- MCQs ----------
        mcq_response = generate_mcqs(article_text, language)

        for item in mcq_response.get("mcqs", []):
            MCQ.objects.create(
                news_prid=article.prid,
                language=language,
                question=item["question"],
                option_a=item["options"]["A"],
                option_b=item["options"]["B"],
                option_c=item["options"]["C"],
                option_d=item["options"]["D"],
                correct_option=item["correct_option"],
                explanation=item["explanation"],
            )

        # ---------- ONE WORD QUESTIONS ----------
        subj_response = generate_subjectives(article_text, language)

        for item in subj_response.get("one_word_questions", []):
            OneWordQuestion.objects.create(
                news_prid=article.prid,
                language=language,
                question=item["question"],
                correct_answer=item["answer"],
            )

        self.stdout.write(
            f"[OK] Generated questions for {article.prid} ({language})"
        )
