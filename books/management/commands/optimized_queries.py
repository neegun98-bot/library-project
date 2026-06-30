from django.core.management.base import BaseCommand
from django.db import connection
from books.models import Book
from django.db.models import Avg

class Command(BaseCommand):
    help = 'Демонстрирует оптимизацию запросов'

    def handle(self, *args, **kwargs):
        self.stdout.write('=' * 70)
        self.stdout.write('ОПТИМИЗАЦИЯ ЗАПРОСОВ')
        self.stdout.write('=' * 70)

        self.stdout.write('\n📌 БЕЗ ОПТИМИЗАЦИИ:')
        connection.queries_log.clear()
        books = Book.objects.all()[:10]
        for book in books:
            publisher_name = book.publisher.name
        self.stdout.write(f'  📊 Запросов: {len(connection.queries)}')

        self.stdout.write('\n📌 С select_related:')
        connection.queries_log.clear()
        books = Book.objects.select_related('publisher').all()[:10]
        for book in books:
            publisher_name = book.publisher.name
        self.stdout.write(f'  📊 Запросов: {len(connection.queries)} ✅')

        self.stdout.write('\n📌 С prefetch_related:')
        connection.queries_log.clear()
        books = Book.objects.prefetch_related('stores').all()[:10]
        for book in books:
            stores = ', '.join([s.name for s in book.stores.all()])
        self.stdout.write(f'  📊 Запросов: {len(connection.queries)} ✅')

        self.stdout.write('\n📌 Комбинированная оптимизация:')
        connection.queries_log.clear()
        books = Book.objects.select_related('publisher').prefetch_related('stores', 'reviews').annotate(
            avg_rating=Avg('reviews__rating')
        ).all()[:10]
        for book in books:
            pass
        self.stdout.write(f'  📊 Запросов: {len(connection.queries)} ✅')

        self.stdout.write('\n' + '=' * 70)
        self.stdout.write('✅ ОПТИМИЗАЦИЯ ЗАВЕРШЕНА')
