import json

from pyramid.view import view_config
from pyramid.response import Response

from .. import models


@view_config(route_name='api_matakuliah', request_method='GET', renderer='json')
def get_matakuliah(request):
    data = request.dbsession.query(models.Matakuliah).all()
    return [item.to_dict() for item in data]


@view_config(route_name='api_matakuliah_detail', request_method='GET', renderer='json')
def get_matakuliah_detail(request):
    item = request.dbsession.query(models.Matakuliah).filter_by(
        id=int(request.matchdict['id'])
    ).first()

    if item is None:
        return Response(
            json_body={'message': 'Matakuliah tidak ditemukan'},
            status=404
        )

    return item.to_dict()


@view_config(route_name='api_matakuliah_tambah', request_method='POST', renderer='json')
def tambah_matakuliah(request):
    data = request.json_body

    required = ['kode_mk', 'nama_mk', 'sks', 'semester']
    if not all(field in data and data[field] not in (None, '') for field in required):
        return Response(
            json_body={'message': 'Semua field wajib diisi'},
            status=400
        )

    try:
        sks = int(data['sks'])
        semester = int(data['semester'])
        if sks <= 0 or semester <= 0:
            raise ValueError
    except (ValueError, TypeError):
        return Response(
            json_body={'message': 'SKS dan semester harus lebih dari 0'},
            status=400
        )

    item = models.Matakuliah(
        kode_mk=data['kode_mk'],
        nama_mk=data['nama_mk'],
        sks=sks,
        semester=semester
    )

    request.dbsession.add(item)
    request.dbsession.flush()

    return item.to_dict()


@view_config(route_name='api_matakuliah_edit', request_method='PUT', renderer='json')
def edit_matakuliah(request):
    item = request.dbsession.query(models.Matakuliah).filter_by(
        id=int(request.matchdict['id'])
    ).first()

    if item is None:
        return Response(
            json_body={'message': 'Matakuliah tidak ditemukan'},
            status=404
        )

    data = request.json_body

    for field in ['kode_mk', 'nama_mk', 'sks', 'semester']:
        if field in data:
            setattr(item, field, data[field])

    try:
        item.sks = int(item.sks)
        item.semester = int(item.semester)
        if item.sks <= 0 or item.semester <= 0:
            raise ValueError
    except (ValueError, TypeError):
        return Response(
            json_body={'message': 'SKS dan semester harus lebih dari 0'},
            status=400
        )

    request.dbsession.flush()
    return item.to_dict()


@view_config(route_name='api_matakuliah_hapus', request_method='DELETE', renderer='json')
def hapus_matakuliah(request):
    item = request.dbsession.query(models.Matakuliah).filter_by(
        id=int(request.matchdict['id'])
    ).first()

    if item is None:
        return Response(
            json_body={'message': 'Matakuliah tidak ditemukan'},
            status=404
        )

    request.dbsession.delete(item)

    return {'message': 'Matakuliah berhasil dihapus'}