from pyramid.view import view_config
from pyramid.response import Response
from sqlalchemy.exc import DBAPIError

from .. import models


@view_config(route_name='home', renderer='../templates/mytemplate.jinja2')
def my_view(request):
    try:
        mahasiswa = request.dbsession.query(models.Mahasiswa).all()
    except DBAPIError:
        return Response(
            'Database error',
            content_type='text/plain',
            status=500
        )

    return {
        'mahasiswa': mahasiswa,
        'project': 'pyramid_mahasiswa'
    }


@view_config(
    route_name='tambah_mahasiswa',
    request_method='POST'
)
def tambah_mahasiswa(request):
    data = models.Mahasiswa(
        nim=request.POST.get('nim'),
        nama=request.POST.get('nama'),
        jurusan=request.POST.get('jurusan'),
        angkatan=int(request.POST.get('angkatan'))
    )

    request.dbsession.add(data)
    return Response(
        status=302,
        headerlist=[('Location', request.route_url('home'))]
    )


@view_config(
    route_name='hapus_mahasiswa',
    request_method='POST'
)
def hapus_mahasiswa(request):
    mahasiswa = request.dbsession.query(
        models.Mahasiswa
    ).filter_by(id=int(request.POST.get('id'))).first()

    if mahasiswa:
        request.dbsession.delete(mahasiswa)

    return Response(
        status=302,
        headerlist=[('Location', request.route_url('home'))]
    )

@view_config(
    route_name='edit_mahasiswa',
    request_method='GET',
    renderer='../templates/edit.jinja2'
)
def form_edit_mahasiswa(request):
    mahasiswa = request.dbsession.query(
        models.Mahasiswa
    ).filter_by(id=int(request.matchdict['id'])).first()

    if mahasiswa is None:
        return Response('Data mahasiswa tidak ditemukan', status=404)

    return {'mahasiswa': mahasiswa}


@view_config(
    route_name='edit_mahasiswa',
    request_method='POST'
)
def update_mahasiswa(request):
    mahasiswa = request.dbsession.query(
        models.Mahasiswa
    ).filter_by(id=int(request.matchdict['id'])).first()

    if mahasiswa is None:
        return Response('Data mahasiswa tidak ditemukan', status=404)

    mahasiswa.nim = request.POST.get('nim')
    mahasiswa.nama = request.POST.get('nama')
    mahasiswa.jurusan = request.POST.get('jurusan')
    mahasiswa.angkatan = int(request.POST.get('angkatan'))

    return Response(
        status=302,
        headerlist=[('Location', request.route_url('home'))]
    )