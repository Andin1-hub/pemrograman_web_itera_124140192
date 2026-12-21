
from pyramid.view import view_config
from marshmallow import ValidationError

from ..services import BookService
from ..schemas import BookSchema, BookCreateSchema, BookUpdateSchema
from ..models.category import Category


book_schema = BookSchema()
book_create_schema = BookCreateSchema()
book_update_schema = BookUpdateSchema()


@view_config(route_name="api_books", request_method="GET", renderer="json")
def get_books(request):
    books = BookService.get_all(request.dbsession)
    return book_schema.dump(books, many=True)


@view_config(route_name="api_books", request_method="POST", renderer="json")
def create_book(request):
    try:
        data = book_create_schema.load(request.json_body)

        category = request.dbsession.get(Category, data["category_id"])

        if category is None:
            request.response.status = 400
            return {"message": "Category not found"}

        book = BookService.create(request.dbsession, data)
        return book_schema.dump(book)

    except ValidationError as error:
        request.response.status = 400
        return {"errors": error.messages}


@view_config(route_name="api_book_detail", request_method="GET", renderer="json")
def get_book(request):
    book = BookService.get_by_id(
        request.dbsession,
        int(request.matchdict["id"])
    )

    if book is None:
        request.response.status = 404
        return {"message": "Book not found"}

    return book_schema.dump(book)


@view_config(route_name="api_book_detail", request_method="PUT", renderer="json")
def update_book(request):
    book = BookService.get_by_id(
        request.dbsession,
        int(request.matchdict["id"])
    )

    if book is None:
        request.response.status = 404
        return {"message": "Book not found"}

    try:
        data = book_update_schema.load(request.json_body, partial=True)

        if "category_id" in data:
            category = request.dbsession.get(Category, data["category_id"])

            if category is None:
                request.response.status = 400
                return {"message": "Category not found"}

        book = BookService.update(request.dbsession, book, data)
        return book_schema.dump(book)

    except ValidationError as error:
        request.response.status = 400
        return {"errors": error.messages}


@view_config(route_name="api_book_detail", request_method="DELETE", renderer="json")
def delete_book(request):
    book = BookService.get_by_id(
        request.dbsession,
        int(request.matchdict["id"])
    )

    if book is None:
        request.response.status = 404
        return {"message": "Book not found"}

    BookService.delete(request.dbsession, book)
    return {"message": "Book deleted successfully"}
