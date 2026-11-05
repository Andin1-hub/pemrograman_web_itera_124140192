import { useEffect, useState } from 'react';
import PropTypes from 'prop-types';

function BookForm({ onSubmit, initialBook, onCancel }) {
  const [title, setTitle] = useState('');
  const [author, setAuthor] = useState('');
  const [status, setStatus] = useState('Milik');
  const [error, setError] = useState('');

  useEffect(() => {
    setTitle(initialBook?.title || '');
    setAuthor(initialBook?.author || '');
    setStatus(initialBook?.status || 'Milik');
    setError('');
  }, [initialBook]);

  function handleSubmit(event) {
    event.preventDefault();

    if (!title.trim() || !author.trim()) {
      setError('Judul dan nama penulis wajib diisi!');
      return;
    }

    onSubmit({
      title: title.trim(),
      author: author.trim(),
      status,
    });

    setTitle('');
    setAuthor('');
    setStatus('Milik');
    setError('');
  }

  return (
    <form className="book-form" onSubmit={handleSubmit}>
      <h2>{initialBook ? 'Edit Buku' : 'Tambah Buku Baru'}</h2>

      {error && <p className="error-message">{error}</p>}

      <label htmlFor="title">Judul Buku</label>
      <input
        id="title"
        value={title}
        onChange={e => setTitle(e.target.value)}
        placeholder="Masukkan judul buku"
      />

      <label htmlFor="author">Nama Penulis</label>
      <input
        id="author"
        value={author}
        onChange={e => setAuthor(e.target.value)}
        placeholder="Masukkan nama penulis"
      />

      <label htmlFor="status">Status Buku</label>
      <select
        id="status"
        value={status}
        onChange={e => setStatus(e.target.value)}
      >
        <option value="Milik">Milik</option>
        <option value="Sedang Dibaca">Sedang Dibaca</option>
        <option value="Ingin Dibeli">Ingin Dibeli</option>
      </select>

      <button type="submit">
        {initialBook ? 'Simpan Perubahan' : 'Tambah Buku'}
      </button>

      {initialBook && (
        <button type="button" className="cancel-btn" onClick={onCancel}>
          Batal
        </button>
      )}
    </form>
  );
}

BookForm.propTypes = {
  onSubmit: PropTypes.func.isRequired,
  initialBook: PropTypes.shape({
    id: PropTypes.string,
    title: PropTypes.string,
    author: PropTypes.string,
    status: PropTypes.string,
  }),
  onCancel: PropTypes.func,
};

BookForm.defaultProps = {
  initialBook: null,
  onCancel: () => {},
};

export default BookForm;