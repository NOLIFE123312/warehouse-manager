import os
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

load_dotenv(Path(__file__).resolve().parent / ".env", override=True)

#  Берем адрес Postgres из .env (если его нет — запасной вариант SQLite)
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///warehouse_db.sqlite")

#  Параметр check_same_thread понимает только SQLite; для Postgres передаем пустой словарь {}
connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}

engine = create_engine(DATABASE_URL, connect_args=connect_args)
Base = declarative_base()


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    price = Column(Integer, nullable=False)
    stock = Column(Integer, default=0)


Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)