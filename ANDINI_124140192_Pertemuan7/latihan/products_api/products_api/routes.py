def includeme(config):
    config.add_static_view('static', 'static', cache_max_age=3600)

    config.add_route('home', '/')

    # Route untuk API Products
    config.add_route('api_products', '/api/products')

    # Route untuk detail Product
    config.add_route('api_product_detail', '/api/products/{id}')