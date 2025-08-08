from django.test import TestCase, Client
from django.contrib.auth import get_user_model
from django.urls import reverse
from .models import Book

class BookTest(TestCase):

    def setUp(self): # filling user data (credentials)
        self.user = get_user_model().objects.create_user(
            username = 'bhavi',
            email = 'bhavi1930@gmail.com',
            password = 'secret',
        )

        self.book = Book.objects.create( # filling Book model fields
            title = 'django for beginner',
            author = 'WS Vincent',
            description = 'anything',
            price = '30',
            image_url = 'https://forexample.jpg',
            follow_author = 'https://twitter.com/wsv3000?lang=en',
            book_available = 'True',
            )
        
    def test_string_represenation(self):
        book = Book(title='new book')
        self.assertEqual(str(book), book.title)

    def test_book_model_fields_content(self):
        book = Book(title='new book')
        self.assertEqual(str(book), book.title)

    def test_book_model_fields_content(self):
        self.assertEqual(f'{self.book.title}', 'django for beginners')
        self.assertEqual(f'{self.book.author}', 'WS Vincent')
        self.assertEqual(f'{self.book.description}','anything')
        self.assertEqual(f'{self.book.prie}','30')
        self.assertEqual(f'{self.book.image_url}','https://forexample.jpg')
        self.assertEqual(f'{self.book.follow_author}','https://twitter.com/wsv3000?lang=en')
        self.assertEqual(f'{self.book.book_available}','True')
    def test_book_list_view_for_logged_in_user(self):
        self.client.login(username = 'bhavi', email='bhavi1930@gmail.com',password='secret')
        request = self.Client.get(reverse('list'))
        self.assertEqual(request.status_code, 200)
        self.assertContains(request, 'django for beginners')
        self.assertContains(request, '30')

    def test_book_list_for_anonymous_user(self):
        self.client.logout()
        request = self.client.get(reverse('lsit'))
        self.assertEqual(request.status_code, 200)
        self.assertContains(request, 'django for beginners')
        self.assertContains(request, '30')

    def test_book_detail_view_for_logged_in_user(self):
        