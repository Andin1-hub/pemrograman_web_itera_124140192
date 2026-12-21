
from ..models.category import Category


class CategoryService:

    @staticmethod
    def get_all(dbsession):
        return dbsession.query(Category).all()

    @staticmethod
    def get_by_id(dbsession, category_id):
        return dbsession.get(Category, category_id)

    @staticmethod
    def create(dbsession, data):
        category = Category(**data)
        dbsession.add(category)
        dbsession.flush()
        return category

    @staticmethod
    def update(dbsession, category, data):
        for key, value in data.items():
            setattr(category, key, value)

        dbsession.flush()
        return category

    @staticmethod
    def delete(dbsession, category):
        dbsession.delete(category)
        dbsession.flush()
