
from marshmallow import Schema, fields, validate


class BookSchema(Schema):
    id = fields.Integer(dump_only=True)

    title = fields.String(
        required=True,
        validate=validate.Length(min=2, max=150)
    )

    author = fields.String(
        required=True,
        validate=validate.Length(min=2, max=100)
    )

    isbn = fields.String(
        required=True,
        validate=validate.Length(min=5, max=20)
    )

    price = fields.Float(
        required=True,
        validate=validate.Range(min=0.01)
    )

    description = fields.String(
        allow_none=True
    )

    category_id = fields.Integer(
        required=True,
        validate=validate.Range(min=1)
    )


class BookCreateSchema(BookSchema):
    pass


class BookUpdateSchema(Schema):
    title = fields.String(
        validate=validate.Length(min=2, max=150)
    )

    author = fields.String(
        validate=validate.Length(min=2, max=100)
    )

    price = fields.Float(
        validate=validate.Range(min=0.01)
    )

    description = fields.String(
        allow_none=True
    )

    category_id = fields.Integer(
        validate=validate.Range(min=1)
    )
