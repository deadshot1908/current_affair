from django.db import models


class BaseNews(models.Model):
    """
    Abstract base model for common fields
    """
    prid = models.CharField(max_length=50, unique=True)

    image_url = models.URLField(null=True, blank=True)
    url = models.URLField(null=True, blank=True)

    date_raw = models.CharField(max_length=255, null=True, blank=True)
    published_at = models.DateTimeField(null=True, blank=True)

    source = models.CharField(max_length=50, default="PIB")

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        abstract = True


class NewsEnglish(BaseNews):
    title = models.TextField()
    content = models.TextField()
    has_questions = models.BooleanField(default=False)


    def __str__(self):
        return f"[EN] {self.title[:60]}"


class NewsHindi(BaseNews):
    title = models.TextField()
    content = models.TextField()
    has_questions = models.BooleanField(default=False)


    def __str__(self):
        return f"[HI] {self.title[:60]}"
    
class MCQ(models.Model):
    news_prid = models.CharField(max_length=50)
    language = models.CharField(max_length=2)

    question = models.TextField()

    option_a = models.TextField()
    option_b = models.TextField()
    option_c = models.TextField()
    option_d = models.TextField()

    correct_option = models.CharField(max_length=1)
    explanation = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)


class OneWordQuestion(models.Model):
    news_prid = models.CharField(max_length=50)
    language = models.CharField(max_length=2)

    question = models.TextField()
    correct_answer = models.CharField(max_length=255)

    created_at = models.DateTimeField(auto_now_add=True)
