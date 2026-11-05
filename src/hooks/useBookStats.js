import { useMemo } from 'react';

function useBookStats(books) {
  return useMemo(() => ({
    total: books.length,
    milik: books.filter(book => book.status === 'Milik').length,
    dibaca: books.filter(
      book => book.status === 'Sedang Dibaca'
    ).length,
    inginDibeli: books.filter(
      book => book.status === 'Ingin Dibeli'
    ).length,
  }), [books]);
}

export default useBookStats;