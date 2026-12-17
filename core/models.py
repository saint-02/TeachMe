
from django.db import models
from django.conf import settings


class NewsArticle(models.Model):

    class Category(models.TextChoices):
        EDUCATION = 'education', 'Education'
        TECHNOLOGY = 'technology', 'Technology'
        SCHOLARSHIPS = 'scholarships', 'Scholarships'
        CAREERS = 'careers', 'Career Opportunities'
        CAMPUS = 'campus', 'Campus Updates'

    title = models.CharField(max_length=200)

    category = models.CharField(
        max_length=30,
        choices=Category.choices,
        default=Category.EDUCATION
    )

    content = models.TextField()

    image = models.ImageField(
        upload_to='news/',
        blank=True,
        null=True
    )

    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='news_articles'
    )

    is_published = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    published_at = models.DateTimeField(blank=True, null=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-published_at', '-created_at']
        