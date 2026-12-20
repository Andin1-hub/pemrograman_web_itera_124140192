import PropTypes from 'prop-types';

function BookFilter({ search, setSearch, filter, setFilter }) {
  return (
    <div className="filter-container">
      <input
        placeholder="Cari judul atau penulis..."
        value={search}
        onChange={e => setSearch(e.target.value)}
      />

      <select
        value={filter}
        onChange={e => setFilter(e.target.value)}
      >
        <option value="Semua">Semua Status</option>
        <option value="Milik">Milik</option>
        <option value="Sedang Dibaca">Sedang Dibaca</option>
        <option value="Ingin Dibeli">Ingin Dibeli</option>
      </select>
    </div>
  );
}

BookFilter.propTypes = {
  search: PropTypes.string.isRequired,
  setSearch: PropTypes.func.isRequired,
  filter: PropTypes.string.isRequired,
  setFilter: PropTypes.func.isRequired,
};

export default BookFilter;