
from ..models.book import Book


class BookService:

    @staticmethod
    def get_all(dbsession):
        return dbsession.query(Book).all()

    @staticmethod
    def get_by_id(dbsession, book_id):
        return dbsession.get(Book, book_id)

    @staticmethod
    def create(dbsession, data):
        book = Book(**data)
        dbsession.add(book)
        dbsession.flush()
        return book

    @staticmethod
    def update(dbsession, book, data):
        for key, value in data.items():
            setattr(book, key, value)

        dbsession.flush()
        return book

    @staticmethod
    def delete(dbsession, book):
        dbsession.delete(book)
        dbsession.flush()
