import { useBooks } from '../context/BookContext';
import useBookStats from '../hooks/useBookStats';

function Stats() {
  const { books } = useBooks();
  const stats = useBookStats(books);

  return (
    <main className="container">
      <section className="welcome">
        <h1>Statistik Buku</h1>
        <p>Ringkasan koleksi buku pribadimu.</p>
      </section>

      <div className="stats-grid">
        <div className="stat-card">
          <h3>Total Buku</h3>
          <p>{stats.total}</p>
        </div>

        <div className="stat-card">
          <h3>Buku Milik</h3>
          <p>{stats.milik}</p>
        </div>

        <div className="stat-card">
          <h3>Sedang Dibaca</h3>
          <p>{stats.dibaca}</p>
        </div>

        <div className="stat-card">
          <h3>Ingin Dibeli</h3>
          <p>{stats.inginDibeli}</p>
        </div>
      </div>
    </main>
  );
}

export default Stats;