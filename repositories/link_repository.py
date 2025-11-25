# Тут хранится логика работы с базами данных.

# В данных классах не должно быть бизнес-логики, только простые запросы: считать, удалить, добавить и тд.

from h.project_1.infrastructure.db_connection import create_all_tables, sqlite_connection
from h.project_1.persistent.link import Link, LinkUsage
from sqlalchemy import insert, select

class LinkRepository:
    def __init__(self) -> None:
        self._sessionmaker = sqlite_connection()
        create_all_tables()
    async def create_link(self, short_link: str, real_link: str) -> None:
        stmp = insert(Link).values({"short_link": short_link, "real_link": real_link})

        async with self._sessionmaker() as session:
            await session.execute(stmp)
            await session.commit()

    async def get_link(self, short_link: str) -> Link | None:
        stmp = select(Link).where(Link.short_link == short_link).limit(1)

        async with self._sessionmaker() as session:
            resp = await session.execute(stmp)
        row = resp.fetchone()
        if row is None:
            return None
        return row[0]
    async def create_link_usage(self, link_id: int, ip_address: str, user_agent: str) -> None:
        stmp = insert(LinkUsage).values({
            "link_id": link_id,
            "ip_address": ip_address,
            "user_agent": user_agent
        })

        async with self._sessionmaker() as session:
            await session.execute(stmp)
            await session.commit()

    async def get_link_statistics(self, short_link: str) -> list[LinkUsage]:
        stmp = select(LinkUsage).join(Link).where(Link.short_link == short_link)
        async with self._sessionmaker() as session:
            resp = await session.execute(stmp)
        return [row[0] for row in resp.fetchall()]
