import argparse
import sys

from pyramid.paster import bootstrap, setup_logging
from sqlalchemy.exc import OperationalError

from .. import models


def setup_models(dbsession):
    """Add initial data to the database."""

    matakuliah_data = [
        {
            'kode_mk': 'PAW101',
            'nama_mk': 'Pemrograman Aplikasi Web',
            'sks': 3,
            'semester': 5,
        },
        {
            'kode_mk': 'BD101',
            'nama_mk': 'Basis Data',
            'sks': 3,
            'semester': 3,
        },
        {
            'kode_mk': 'PBO101',
            'nama_mk': 'Pemrograman Berorientasi Objek',
            'sks': 3,
            'semester': 4,
        },
    ]

    for data in matakuliah_data:
        existing = dbsession.query(models.Matakuliah).filter_by(
            kode_mk=data['kode_mk']
        ).first()

        if existing is None:
            dbsession.add(models.Matakuliah(**data))


def parse_args(argv):
    parser = argparse.ArgumentParser()
    parser.add_argument(
        'config_uri',
        help='Configuration file, e.g., development.ini',
    )
    return parser.parse_args(argv[1:])


def main(argv=sys.argv):
    args = parse_args(argv)
    setup_logging(args.config_uri)
    env = bootstrap(args.config_uri)

    try:
        with env['request'].tm:
            dbsession = env['request'].dbsession
            setup_models(dbsession)
    except OperationalError:
        print('''
Pyramid is having a problem using your SQL database.
Pastikan database aktif dan migrasi Alembic sudah dijalankan.
''')

if __name__ == '__main__':
    main()     