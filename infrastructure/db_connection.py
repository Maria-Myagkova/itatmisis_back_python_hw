# Тут лежат инфраструктурные утилиты, например, коннекты СУБД
from h.project_1.persistent.link import Base
from sqlalchemy import create_engine
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
# Говорим где будет лежать наша база данных - в файле db.sqlite
_url = "/db.sqlite" # путь к файду SQLite базы данных

def sqlite_connection() -> async_sessionmaker[AsyncSession]:
    # Создаем "движок" - главный механизм для связи с базой данных
    # Используем асинхронную версию чтобы не тормозить программу
    engine = create_async_engine(f"sqlite+aiosqlite:///{_url}", connect_args={"check_same_thread": False})
    # Создаем "движок" - главный механизм для связи с базой данных
    # Используем асинхронную версию чтобы не тормозить программу
    return async_sessionmaker(autocommit=False, autoflush=False, bind=engine)

def create_all_tables() -> None:
    # Создаем движок - подключаем мотор к базе
    engine = create_engine(f"sqlite:///{_url}", connect_args = {"check_same_thread":False})
    # "sqlite://{_url}" - говорим: "используй SQLite базу в файле /db.sqlite"
    # connect_args={"check_same_thread": False} - говорим: "разрешай подключаться из разных мест"
    Base.metadata.create_all(bind=engine)