from django.contrib import admin

from .models import Book


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'year', 'genre', 'price', 'in_stock')
    list_filter = ('in_stock', 'genre', 'year')
    search_fields = ('title', 'author')
    list_editable = ('price', 'in_stock')
    ordering = ('title',)
