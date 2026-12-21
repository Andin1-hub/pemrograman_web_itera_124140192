
def includeme(config):
    config.add_static_view(
        "static",
        "static",
        cache_max_age=3600
    )

    # Halaman utama
    config.add_route("home", "/")

    # API Category
    config.add_route("api_categories", "/api/categories")
    config.add_route("api_category_detail", "/api/categories/{id}")

    # API Book
    config.add_route("api_books", "/api/books")
    config.add_route("api_book_detail", "/api/books/{id}")
