from django.contrib import admin
from .models import Book, Publisher, Store, Review

@admin.register(Publisher)
class PublisherAdmin(admin.ModelAdmin):
    list_display = ['name', 'country', 'created_at']
    list_filter = ['country', 'created_at']
    search_fields = ['name', 'country']
    ordering = ['name']


class ReviewInline(admin.TabularInline):
    model = Review
    extra = 1
    fields = ['reviewer_name', 'rating', 'comment']


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'publisher', 'published_date', 'price', 'average_rating']
    list_filter = ['publisher', 'published_date', 'stores']
    search_fields = ['title', 'author', 'isbn']
    filter_horizontal = ['stores']
    readonly_fields = ['average_rating']
    inlines = [ReviewInline]
    fieldsets = (
        ('Основная информация', {
            'fields': ('title', 'author', 'publisher', 'published_date', 'isbn')
        }),
        ('Дополнительная информация', {
            'fields': ('description', 'price', 'stores')
        }),
        ('Статистика', {
            'fields': ('average_rating',),
            'classes': ('collapse',)
        }),
    )


@admin.register(Store)
class StoreAdmin(admin.ModelAdmin):
    list_display = ['name', 'city', 'address', 'book_count', 'created_at']
    list_filter = ['city', 'created_at']
    search_fields = ['name', 'city']
    readonly_fields = ['book_count']


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['book', 'reviewer_name', 'rating', 'created_at']
    list_filter = ['rating', 'created_at']
    search_fields = ['book__title', 'reviewer_name', 'comment']
    ordering = ['-created_at']
