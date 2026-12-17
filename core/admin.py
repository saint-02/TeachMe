
from django.contrib import admin
from .models import NewsArticle


@admin.register(NewsArticle)
class NewsArticleAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'category',
        'author',
        'is_published',
        'published_at',
    )

    list_filter = (
        'category',
        'is_published',
        'created_at',
    )

    search_fields = (
        'title',
        'content',
        'author__username',
    )

    list_editable = ('is_published',)

    readonly_fields = ('created_at', 'updated_at')

