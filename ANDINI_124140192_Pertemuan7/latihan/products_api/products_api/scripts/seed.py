from pyramid.paster import bootstrap, setup_logging
from sqlalchemy.exc import OperationalError

from .. import models


def setup_models(dbsession):
    products = [
        {
            'name': 'Laptop ASUS',
            'description': 'Laptop untuk kebutuhan perkuliahan',
            'price': 7500000,
            'sku': 'PRD001',
            'is_active': True,
        },
        {
            'name': 'Mouse Logitech',
            'description': 'Mouse wireless',
            'price': 250000,
            'sku': 'PRD002',
            'is_active': True,
        },
        {
            'name': 'Keyboard Mechanical',
            'description': 'Keyboard mechanical RGB',
            'price': 550000,
            'sku': 'PRD003',
            'is_active': True,
        },
    ]

    for data in products:
        existing = dbsession.query(models.Product).filter_by(
            sku=data['sku']
        ).first()

        if existing is None:
            dbsession.add(models.Product(**data))


def main():
    config_uri = 'development.ini'
    setup_logging(config_uri)
    env = bootstrap(config_uri)

    try:
        with env['request'].tm:
            dbsession = env['request'].dbsession
            setup_models(dbsession)

        print('Data Product berhasil ditambahkan.')

    except OperationalError as error:
        print('Database error:', error)

    finally:
        env['closer']()


if __name__ == '__main__':
    main()