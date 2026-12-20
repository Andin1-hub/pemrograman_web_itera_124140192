def includeme(config):
    config.add_static_view('static', 'static', cache_max_age=3600)

    # Route Mahasiswa
    config.add_route('home', '/')
    config.add_route('tambah_mahasiswa', '/tambah')
    config.add_route('hapus_mahasiswa', '/hapus')
    config.add_route('edit_mahasiswa', '/edit/{id}')

    # API Matakuliah
    config.add_route(
        'api_matakuliah',
        '/api/matakuliah',
        request_method='GET'
    )

    config.add_route(
        'api_matakuliah_detail',
        '/api/matakuliah/{id}',
        request_method='GET'
    )

    config.add_route(
        'api_matakuliah_tambah',
        '/api/matakuliah',
        request_method='POST'
    )

    config.add_route(
        'api_matakuliah_edit',
        '/api/matakuliah/{id}',
        request_method='PUT'
    )

    config.add_route(
        'api_matakuliah_hapus',
        '/api/matakuliah/{id}',
        request_method='DELETE'
    )

    config.scan()