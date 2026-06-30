from django.core.management.base import BaseCommand
from django.db.models import Count, Avg, Q
from books.models import Book, Store
from datetime import date

class Command(BaseCommand):
    help = 'Выполняет сложные запросы'

    def handle(self, *args, **kwargs):
        self.stdout.write('=' * 70)
        self.stdout.write('ВЫПОЛНЕНИЕ СЛОЖНЫХ ЗАПРОСОВ')
        self.stdout.write('=' * 70)

        self.stdout.write('\n📌 ЗАПРОС 1: Книги издательств из России')
        russian_books = Book.objects.filter(publisher__country='Россия')
        self.stdout.write(f'  📚 Найдено книг: {russian_books.count()}')

        self.stdout.write('\n📌 ЗАПРОС 2: Книги в магазинах Москвы')
        moscow_books = Book.objects.filter(stores__city='Москва').distinct()
        self.stdout.write(f'  📚 Найдено книг: {moscow_books.count()}')

        self.stdout.write('\n📌 ЗАПРОС 3: Книги со средней оценкой выше 4.5')
        high_rated_books = Book.objects.annotate(avg_rating=Avg('reviews__rating')).filter(avg_rating__gte=4.5)
        self.stdout.write(f'  📚 Найдено книг: {high_rated_books.count()}')

        self.stdout.write('\n📌 ЗАПРОС 4: Количество книг в каждом магазине')
        store_books_count = Store.objects.annotate(book_count=Count('books')).order_by('-book_count')
        for store in store_books_count:
            self.stdout.write(f'  📚 {store.name} ({store.city}) - {store.book_count} книг')

        self.stdout.write('\n📌 ЗАПРОС 5: Магазины с книгами после 2010 года')
        stores_with_recent = Store.objects.filter(
            books__published_date__gte=date(2010, 1, 1)
        ).annotate(
            recent_count=Count('books', filter=Q(books__published_date__gte=date(2010, 1, 1)))
        ).order_by('-recent_count')
        for store in stores_with_recent:
            self.stdout.write(f'  📚 {store.name} ({store.city}) - {store.recent_count} книг после 2010')

        self.stdout.write('\n' + '=' * 70)
        self.stdout.write('✅ ВСЕ ЗАПРОСЫ ВЫПОЛНЕНЫ')
