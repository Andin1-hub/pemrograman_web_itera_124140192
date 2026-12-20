import PropTypes from 'prop-types';

function BookItem({ book, onEdit, onDelete }) {
  return (
    <article className="book-card">
      <div>
        <h3>{book.title}</h3>
        <p>Penulis: {book.author}</p>
        <span className="status-badge">{book.status}</span>
      </div>

      <div>
        <button onClick={() => onEdit(book)}>Edit</button>
        <button
          className="delete-btn"
          onClick={() => onDelete(book.id)}
        >
          Hapus
        </button>
      </div>
    </article>
  );
}

BookItem.propTypes = {
  book: PropTypes.shape({
    id: PropTypes.string.isRequired,
    title: PropTypes.string.isRequired,
    author: PropTypes.string.isRequired,
    status: PropTypes.string.isRequired,
  }).isRequired,
  onEdit: PropTypes.func.isRequired,
  onDelete: PropTypes.func.isRequired,
};

export default BookItem;