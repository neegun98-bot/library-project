from django.core.management.base import BaseCommand
from books.models import Publisher, Book, Store, Review
from datetime import date
import random

class Command(BaseCommand):
    help = 'Заполняет базу данных тестовыми данными'

    def handle(self, *args, **kwargs):
        self.stdout.write('Заполнение базы данных тестовыми данными...')

        publishers_data = [
            {'name': 'Эксмо', 'country': 'Россия'},
            {'name': 'АСТ', 'country': 'Россия'},
            {'name': 'Penguin Random House', 'country': 'США'},
            {'name': 'HarperCollins', 'country': 'США'},
            {'name': 'Macmillan', 'country': 'Великобритания'},
            {'name': 'Азбука-Аттикус', 'country': 'Россия'},
            {'name': 'Альпина Паблишер', 'country': 'Россия'},
            {'name': 'Simon & Schuster', 'country': 'США'},
        ]

        publishers = []
        for p_data in publishers_data:
            publisher, created = Publisher.objects.get_or_create(
                name=p_data['name'],
                defaults={'country': p_data['country']}
            )
            publishers.append(publisher)
            self.stdout.write(f'  ✅ Создано издательство: {publisher.name}')

        stores_data = [
            {'name': 'Библио-Глобус', 'city': 'Москва', 'address': 'ул. Тверская, д. 15'},
            {'name': 'Московский Дом Книги', 'city': 'Москва', 'address': 'ул. Новый Арбат, д. 8'},
            {'name': 'Bookshop', 'city': 'Москва', 'address': 'ул. Покровка, д. 12'},
            {'name': 'Читай-город', 'city': 'Санкт-Петербург', 'address': 'Невский пр., д. 45'},
            {'name': 'Буквоед', 'city': 'Санкт-Петербург', 'address': 'Невский пр., д. 56'},
            {'name': 'Waterstones', 'city': 'Лондон', 'address': 'Piccadilly, 203'},
            {'name': 'Barnes & Noble', 'city': 'Нью-Йорк', 'address': '5th Avenue, 555'},
            {'name': 'Академкнига', 'city': 'Москва', 'address': 'ул. Дмитрия Ульянова, д. 12'},
        ]

        stores = []
        for s_data in stores_data:
            store, created = Store.objects.get_or_create(
                name=s_data['name'],
                defaults={'city': s_data['city'], 'address': s_data['address']}
            )
            stores.append(store)
            self.stdout.write(f'  ✅ Создан магазин: {store.name}')

        books_data = [
            {'title': 'Война и мир', 'author': 'Лев Толстой', 'publisher': 'Эксмо', 'year': 1869, 'price': 1200.00},
            {'title': 'Преступление и наказание', 'author': 'Фёдор Достоевский', 'publisher': 'АСТ', 'year': 1866, 'price': 850.00},
            {'title': 'Мастер и Маргарита', 'author': 'Михаил Булгаков', 'publisher': 'Азбука-Аттикус', 'year': 1967, 'price': 980.00},
            {'title': '1984', 'author': 'Джордж Оруэлл', 'publisher': 'Penguin Random House', 'year': 1949, 'price': 750.00},
            {'title': 'Скотный двор', 'author': 'Джордж Оруэлл', 'publisher': 'Penguin Random House', 'year': 1945, 'price': 650.00},
            {'title': 'Гарри Поттер', 'author': 'Дж. К. Роулинг', 'publisher': 'Macmillan', 'year': 1997, 'price': 1500.00},
            {'title': 'Идиот', 'author': 'Фёдор Достоевский', 'publisher': 'Эксмо', 'year': 1869, 'price': 890.00},
            {'title': 'Игра престолов', 'author': 'Джордж Р. Р. Мартин', 'publisher': 'HarperCollins', 'year': 1996, 'price': 1800.00},
            {'title': 'Доктор Живаго', 'author': 'Борис Пастернак', 'publisher': 'Альпина Паблишер', 'year': 1957, 'price': 1100.00},
            {'title': 'Сто лет одиночества', 'author': 'Габриэль Гарсиа Маркес', 'publisher': 'Penguin Random House', 'year': 1967, 'price': 1100.00},
            {'title': 'Братья Карамазовы', 'author': 'Фёдор Достоевский', 'publisher': 'АСТ', 'year': 1880, 'price': 1200.00},
        ]

        books = []
        for b_data in books_data:
            publisher = Publisher.objects.get(name=b_data['publisher'])
            book, created = Book.objects.get_or_create(
                title=b_data['title'],
                author=b_data['author'],
                defaults={
                    'publisher': publisher,
                    'published_date': date(b_data['year'], 1, 1),
                    'price': b_data['price'],
                    'description': f'Классическое произведение {b_data["author"]}',
                }
            )
            books.append(book)
            self.stdout.write(f'  ✅ Создана книга: {book.title}')

        for book in books:
            selected_stores = random.sample(stores, random.randint(2, 4))
            book.stores.set(selected_stores)
            self.stdout.write(f'  📚 Книга "{book.title}" добавлена в {len(selected_stores)} магазина(ов)')

        reviewers = ['Иван Петров', 'Мария Иванова', 'Алексей Смирнов', 'Елена Кузнецова']
        for book in books:
            num_reviews = random.randint(3, 6)
            for _ in range(num_reviews):
                rating = random.randint(1, 5)
                Review.objects.create(
                    book=book,
                    rating=rating,
                    comment='Отличная книга!' if rating >= 4 else 'Хорошая книга.',
                    reviewer_name=random.choice(reviewers)
                )
            self.stdout.write(f'  ⭐ Создано {num_reviews} отзывов для книги "{book.title}"')

        self.stdout.write(self.style.SUCCESS('✅ База данных успешно заполнена тестовыми данными!'))
