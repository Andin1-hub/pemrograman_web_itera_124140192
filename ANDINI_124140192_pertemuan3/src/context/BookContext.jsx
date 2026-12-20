import { createContext, useContext } from 'react';
import useLocalStorage from '../hooks/useLocalStorage';

const BookContext = createContext(null);

export function BookProvider({ children }) {
  const [books, setBooks] = useLocalStorage(
    'ruangbaca-books',
    []
  );

  function addBook(book) {
    const newBook = {
      ...book,
      id: `${Date.now()}-${Math.random()}`,
    };

    setBooks(current => [...current, newBook]);
  }

  function updateBook(id, updatedBook) {
    setBooks(current =>
      current.map(book =>
        book.id === id ? { ...book, ...updatedBook } : book
      )
    );
  }

  function deleteBook(id) {
    setBooks(current =>
      current.filter(book => book.id !== id)
    );
  }

  return (
    <BookContext.Provider
      value={{ books, addBook, updateBook, deleteBook }}
    >
      {children}
    </BookContext.Provider>
  );
}

export function useBooks() {
  const context = useContext(BookContext);

  if (!context) {
    throw new Error('useBooks harus digunakan di dalam BookProvider');
  }

  return context;
}