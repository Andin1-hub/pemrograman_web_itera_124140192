from sqlalchemy import (
    Column,
    Integer,
    String,
)

from .meta import Base


class Mahasiswa(Base):
    __tablename__ = 'mahasiswa'

    id = Column(Integer, primary_key=True)
    nim = Column(String(20), unique=True, nullable=False)
    nama = Column(String(100), nullable=False)
    jurusan = Column(String(100), nullable=False)
    angkatan = Column(Integer, nullable=False)