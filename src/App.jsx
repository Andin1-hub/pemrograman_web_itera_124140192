import { Link, Routes, Route } from 'react-router-dom';
import { BookProvider } from './context/BookContext';
import Home from './pages/Home';
import Stats from './pages/Stats';

function App() {
  return (
    <BookProvider>
      <div className="app">
        <header className="navbar">
          <Link to="/" className="brand">RuangBaca</Link>

          <nav>
            <Link to="/">Beranda</Link>
            <Link to="/stats">Statistik</Link>
          </nav>
        </header>

        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/stats" element={<Stats />} />
        </Routes>

        <footer>
          <p>RuangBaca - Manajemen Buku Pribadi</p>
        </footer>
      </div>
    </BookProvider>
  );
}

export default App;