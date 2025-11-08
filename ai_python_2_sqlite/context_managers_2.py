import os
from datetime import datetime
from sqlalchemy import create_engine, Table, Column, ForeignKey, Integer, String, DateTime, Boolean, Float
from sqlalchemy.orm import declarative_base, Mapped, mapped_column, relationship

# Zadanie i komunikaty
print("Zadanie: Utworzenie bazy danych SQLite z dwoma tabelami i definiowaniem kolumn")
print("\nBaza danych SQLite 'baza_sqlite_1.db' zostanie utworzona w katalogu 'baza_sqlite'")

# Utworzenie katalogu, jeśli nie istnieje
os.makedirs("baza_sqlite", exist_ok=True)

# Utworzenie klasy bazowej dla ORM
Base = declarative_base()

# Utworzenie połączenia z bazą danych SQLite
engine = create_engine("sqlite:///baza_sqlite/baza_sqlite_1.db", echo=True)


# Utowrzenie relacji wiele do wielu dla pomiędzy Subject i Experiment.

association_table = Table(
   "Subject_Experiment",
   Base.metadata,
   Column("experiment_id", ForeignKey("Experiment.id")),
   Column("subject_id", ForeignKey("Subject.id"))
)


# Zdefiniowanie tabeli Experiment
class Experiment(Base):
    __tablename__ = "Experiment"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)
    experiment_type: Mapped[int] = mapped_column(Integer)  # unikamy słowa 'type'
    finished: Mapped[bool] = mapped_column(Boolean, default=False)

# Zdefiniowanie tabeli DataPoint
class DataPoint(Base):
    __tablename__ = "DataPoint"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    real_value: Mapped[float] = mapped_column(Float)
    target_value: Mapped[float] = mapped_column(Float)


# Zdefiniowanie tabeli Subject
class Subject(Base):
    __tablename__ = "Subject"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    gdpr_accepted: Mapped[bool] = mapped_column(Boolean, default=False)


# Utworzenie tabel w bazie danych
Base.metadata.create_all(engine)

print("Baza danych 'baza_sqlite_1.db' z dwoma tabelami w katalogu 'baza_sqlite' została utworzona.")

