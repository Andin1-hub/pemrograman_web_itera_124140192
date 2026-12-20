import { describe, it, expect, vi } from 'vitest';
import { render, screen, fireEvent } from '@testing-library/react';
import BookForm from './BookForm';

describe('BookForm', () => {
  it('menampilkan form tambah buku', () => {
    render(<BookForm onSubmit={vi.fn()} />);

    expect(
      screen.getByText('Tambah Buku Baru')
    ).toBeInTheDocument();
  });

  it('menampilkan input judul dan penulis', () => {
    render(<BookForm onSubmit={vi.fn()} />);

    expect(screen.getByLabelText('Judul Buku')).toBeInTheDocument();
    expect(screen.getByLabelText('Nama Penulis')).toBeInTheDocument();
  });

  it('menampilkan error jika form kosong', () => {
    render(<BookForm onSubmit={vi.fn()} />);

    fireEvent.click(screen.getByRole('button', {
      name: 'Tambah Buku',
    }));

    expect(
      screen.getByText('Judul dan nama penulis wajib diisi!')
    ).toBeInTheDocument();
  });

  it('memanggil onSubmit dengan data buku', () => {
    const mockSubmit = vi.fn();

    render(<BookForm onSubmit={mockSubmit} />);

    fireEvent.change(screen.getByLabelText('Judul Buku'), {
      target: { value: 'Belajar React' },
    });

    fireEvent.change(screen.getByLabelText('Nama Penulis'), {
      target: { value: 'Andini' },
    });

    fireEvent.click(screen.getByRole('button', {
      name: 'Tambah Buku',
    }));

    expect(mockSubmit).toHaveBeenCalledWith({
      title: 'Belajar React',
      author: 'Andini',
      status: 'Milik',
    });
  });

  it('menampilkan data saat mode edit', () => {
    const book = {
      id: '1',
      title: 'Belajar React',
      author: 'Andini',
      status: 'Milik',
    };

    render(
      <BookForm onSubmit={vi.fn()} initialBook={book} />
    );

    expect(screen.getByDisplayValue('Belajar React')).toBeInTheDocument();
    expect(screen.getByText('Edit Buku')).toBeInTheDocument();
  });

  it('memanggil onCancel saat tombol batal diklik', () => {
    const mockCancel = vi.fn();

    render(
      <BookForm
        onSubmit={vi.fn()}
        initialBook={{
          id: '1',
          title: 'Belajar React',
          author: 'Andini',
          status: 'Milik',
        }}
        onCancel={mockCancel}
      />
    );

    fireEvent.click(screen.getByRole('button', { name: 'Batal' }));

    expect(mockCancel).toHaveBeenCalled();
  });
});