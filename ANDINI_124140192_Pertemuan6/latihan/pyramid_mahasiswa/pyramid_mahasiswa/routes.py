def includeme(config):
    config.add_static_view('static', 'static', cache_max_age=3600)

    config.add_route('home', '/')
    config.add_route('tambah_mahasiswa', '/tambah')
    config.add_route('hapus_mahasiswa', '/hapus')
    config.add_route('edit_mahasiswa', '/edit/{id}')