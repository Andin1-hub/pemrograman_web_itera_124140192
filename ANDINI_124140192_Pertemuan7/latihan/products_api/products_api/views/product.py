from pyramid.view import view_config
from pyramid.response import Response
from marshmallow import ValidationError

from ..services import ProductService
from ..schemas import (
    ProductSchema,
    ProductCreateSchema,
    ProductUpdateSchema,
)

product_schema = ProductSchema()
product_create_schema = ProductCreateSchema()
product_update_schema = ProductUpdateSchema()


@view_config(
    route_name='api_products',
    request_method='GET',
    renderer='json'
)
def get_products(request):
    """Get all products."""
    products = ProductService.get_all_products(request.dbsession)
    return product_schema.dump(products, many=True)


@view_config(
    route_name='api_product_detail',
    request_method='GET',
    renderer='json'
)
def get_product(request):
    """Get product by ID."""
    product_id = int(request.matchdict['id'])

    product = ProductService.get_product_by_id(
        request.dbsession,
        product_id
    )

    if not product:
        return Response(
            json_body={'error': 'Product not found'},
            status=404
        )

    return product_schema.dump(product)


@view_config(
    route_name='api_products',
    request_method='POST',
    renderer='json'
)
def create_product(request):
    """Create a new product."""
    try:
        data = product_create_schema.load(request.json_body)

        existing = ProductService.get_product_by_sku(
            request.dbsession,
            data['sku']
        )

        if existing:
            return Response(
                json_body={'error': 'SKU already exists'},
                status=409
            )

        product = ProductService.create_product(
            request.dbsession,
            data
        )

        return product_schema.dump(product)

    except ValidationError as error:
        return Response(
            json_body={'errors': error.messages},
            status=400
        )


@view_config(
    route_name='api_product_detail',
    request_method='PUT',
    renderer='json'
)
def update_product(request):
    """Update an existing product."""
    product_id = int(request.matchdict['id'])

    product = ProductService.get_product_by_id(
        request.dbsession,
        product_id
    )

    if not product:
        return Response(
            json_body={'error': 'Product not found'},
            status=404
        )

    try:
        data = product_update_schema.load(request.json_body)

        if 'sku' in data:
            return Response(
                json_body={'error': 'SKU cannot be changed'},
                status=400
            )

        product = ProductService.update_product(
            request.dbsession,
            product,
            data
        )

        return product_schema.dump(product)

    except ValidationError as error:
        return Response(
            json_body={'errors': error.messages},
            status=400
        )


@view_config(
    route_name='api_product_detail',
    request_method='DELETE',
    renderer='json'
)
def delete_product(request):
    """Delete a product."""
    product_id = int(request.matchdict['id'])

    product = ProductService.get_product_by_id(
        request.dbsession,
        product_id
    )

    if not product:
        return Response(
            json_body={'error': 'Product not found'},
            status=404
        )

    ProductService.delete_product(
        request.dbsession,
        product
    )

    return {'message': 'Product successfully deleted'}