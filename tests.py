from main import BooksCollector
import pytest


class TestBooksCollector:

    
    def test_add_new_book(self, collector):
        collector.add_new_book('Гарри Поттер')
        assert 'Гарри Поттер' in collector.books_genre
        assert collector.books_genre["Гарри Поттер"] == ''


    @pytest.mark.parametrize('name, should_be_added', [
        ('', False),
        ('A'*1, True),
        ('A'*40, True),
        ('A'*41, False),
        ('Тестовая Книга', True),
    ])

    def test_add_new_book_invalid_leght(self, collector, name, should_be_added):
        collector.add_new_book(name)
        assert (name in collector.books_genre) == should_be_added

    def test_set_book_genre(self, collector):
        collector.add_new_book('1984')
        collector.set_book_genre('1984', 'Фантастика')
        assert collector.books_genre['1984'] == 'Фантастика'

    def test_set_book_genre_invalid_book(self, collector):
        collector.set_book_genre('Несуществующая книга', 'Фантастика')
        assert 'Несуществующая книга' not in collector.books_genre

    def test_set_book_genre_invalid_genre(self, collector):
        collector.add_new_book('Война и Мир')
        collector.set_book_genre('Война и Мир', 'Несуществующий жанр')
        assert collector.books_genre["Война и Мир"] == ''    

    def test_get_book_genre(self, collector):
        collector.add_new_book('Метро 2033')
        collector.set_book_genre('Метро 2033', 'Фантастика')
        assert collector.get_book_genre('Метро 2033') == "Фантастика"   

    def test_get_books_genre(self, collector):
        collector.add_new_book('Книга 1')
        collector.add_new_book('Книга 2')
        books = collector.get_books_genre()
        assert len(books) == 2
        assert 'Книга 1' in books
        assert 'Книга 2' in books   

    def test_get_books_for_children(self, collector):
        collector.add_new_book('Мультфильм')
        collector.set_book_genre('Мультфильм', 'Мультфильмы')
        collector.add_new_book('Ужастик')
        collector.set_book_genre('Ужастик', 'Ужасы')
        collector.add_new_book('Книга без жанра')
        children_books = collector.get_books_for_children()
        assert 'Мультфильм' in children_books
        assert 'Ужастик' not in children_books
        assert 'Книга без жанра' not in children_books


    def test_add_book_in_favorites(self, collector):
        collector.add_new_book('Любимая книга')
        collector.add_book_in_favorites('Любимая книга')
        assert 'Любимая книга' in collector.favorites    

    def test_add_book_in_favorites_not_exist(self, collector):
        collector.add_book_in_favorites('Несуществующая книга')
        assert 'Несуществующая книга' not in collector.favorites

    def test_delete_book_from_favorites(self, collector):
        collector.add_new_book('Книга для удаления')
        collector.add_book_in_favorites('Книга для удаления')
        collector.delete_book_from_favorites('Книга для удаления')
        assert 'Книга для удаления' not in collector.favorites    

    def test_get_list_of_favorites_books(self, collector):
        collector.add_new_book('Фаворит 1')
        collector.add_new_book('Фаворит 2')
        collector.add_book_in_favorites('Фаворит 1')
        collector.add_book_in_favorites('Фаворит 2')
        favorites = collector.get_list_of_favorites_books()
        assert len(favorites) == 2
        assert 'Фаворит 1' in favorites
        assert 'Фаворит 2' in favorites

    def test_get_books_with_specific_genre(self, collector):
        collector.add_new_book('Фантастика 1')
        collector.add_new_book('Фантастика 2')
        collector.add_new_book('Ужасы 1')
        collector.set_book_genre('Фантастика 1', 'Фантастика')
        collector.set_book_genre('Фантастика 2', 'Фантастика')
        collector.set_book_genre('Ужасы 1', 'Ужасы')

        fantasy_books = collector.get_books_with_specific_genre('Фантастика')
        assert len(fantasy_books) == 2 
        assert 'Фантастика 1' in fantasy_books
        assert 'Фантастика 2' in fantasy_books
        assert 'Ужасы 1' not in fantasy_books



