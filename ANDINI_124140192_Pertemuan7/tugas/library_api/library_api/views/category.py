
from pyramid.view import view_config
from marshmallow import ValidationError

from ..services import CategoryService
from ..schemas import CategorySchema


category_schema = CategorySchema()


@view_config(route_name="api_categories", request_method="GET", renderer="json")
def get_categories(request):
    categories = CategoryService.get_all(request.dbsession)
    return category_schema.dump(categories, many=True)


@view_config(route_name="api_categories", request_method="POST", renderer="json")
def create_category(request):
    try:
        data = category_schema.load(request.json_body)
        category = CategoryService.create(request.dbsession, data)
        return category_schema.dump(category)
    except ValidationError as error:
        request.response.status = 400
        return {"errors": error.messages}


@view_config(route_name="api_category_detail", request_method="GET", renderer="json")
def get_category(request):
    category = CategoryService.get_by_id(
        request.dbsession,
        int(request.matchdict["id"])
    )

    if category is None:
        request.response.status = 404
        return {"message": "Category not found"}

    return category_schema.dump(category)


@view_config(route_name="api_category_detail", request_method="PUT", renderer="json")
def update_category(request):
    category = CategoryService.get_by_id(
        request.dbsession,
        int(request.matchdict["id"])
    )

    if category is None:
        request.response.status = 404
        return {"message": "Category not found"}

    try:
        data = category_schema.load(request.json_body, partial=True)
        category = CategoryService.update(request.dbsession, category, data)
        return category_schema.dump(category)
    except ValidationError as error:
        request.response.status = 400
        return {"errors": error.messages}


@view_config(route_name="api_category_detail", request_method="DELETE", renderer="json")
def delete_category(request):
    category = CategoryService.get_by_id(
        request.dbsession,
        int(request.matchdict["id"])
    )

    if category is None:
        request.response.status = 404
        return {"message": "Category not found"}

    CategoryService.delete(request.dbsession, category)
    return {"message": "Category deleted successfully"}
