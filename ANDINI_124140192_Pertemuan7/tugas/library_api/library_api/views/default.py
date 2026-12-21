
from pyramid.view import view_config


@view_config(route_name="home", renderer="json")
def home(request):
    return {
        "status": "success",
        "message": "LibraryAPI berhasil dijalankan",
        "available_endpoints": {
            "categories": "/api/categories",
            "books": "/api/books"
        }
    }
