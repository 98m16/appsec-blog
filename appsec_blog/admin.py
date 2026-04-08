from django.contrib import admin
from django.utils.html import format_html
from .models import Article


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('titre', 'auteur', 'date_publication', 'image_preview')
    list_filter = ('date_publication', 'auteur')
    search_fields = ('titre', 'contenu', 'auteur')
    date_hierarchy = 'date_publication'
    ordering = ('-date_publication',)

    fieldsets = (
        (None, {
            'fields': ('titre', 'contenu', 'image')
        }),
        ('Métadonnées', {
            'fields': ('auteur', 'date_publication')
        }),
    )

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="width: 50px; height: 50px; object-fit: cover; border-radius: 5px;" />', obj.image.url)
        return '-'
    image_preview.short_description = 'Aperçu'
