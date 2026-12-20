import { useState } from 'react';
import { useBooks } from '../context/BookContext';
import BookForm from '../components/BookForm';
import BookList from '../components/BookList';
import BookFilter from '../components/BookFilter';

function Home() {
  const { books, addBook, updateBook, deleteBook } = useBooks();

  const [editingBook, setEditingBook] = useState(null);
  const [search, setSearch] = useState('');
  const [filter, setFilter] = useState('Semua');

  function handleSubmit(data) {
    if (editingBook) {
      updateBook(editingBook.id, data);
      setEditingBook(null);
    } else {
      addBook(data);
    }
  }

  const filteredBooks = books.filter(book => {
    const matchesSearch =
      book.title.toLowerCase().includes(search.toLowerCase()) ||
      book.author.toLowerCase().includes(search.toLowerCase());

    const matchesFilter =
      filter === 'Semua' || book.status === filter;

    return matchesSearch && matchesFilter;
  });

  function handleDelete(id) {
    if (window.confirm('Yakin ingin menghapus buku ini?')) {
      deleteBook(id);
    }
  }

  return (
    <main className="container">
      <section className="welcome">
        <h1>Perpustakaan Pribadiku</h1>
        <p>Catat dan kelola koleksi buku favoritmu.</p>
      </section>

      <BookForm
        onSubmit={handleSubmit}
        initialBook={editingBook}
        onCancel={() => setEditingBook(null)}
      />

      <section className="library-section">
        <h2>Daftar Koleksi Buku</h2>

        <BookFilter
          search={search}
          setSearch={setSearch}
          filter={filter}
          setFilter={setFilter}
        />

        <BookList
          books={filteredBooks}
          onEdit={setEditingBook}
          onDelete={handleDelete}
        />
      </section>
    </main>
  );
}

export default Home;