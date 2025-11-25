from dataclasses import dataclass
from h.project_1.utils.strings import rand_string
from h.project_1.repositories.link_repository import LinkRepository
from h.project_1.infrastructure.db_connection import create_all_tables


@dataclass
class LinkUsageData:
    id: int
    link_id: int
    ip_address: str
    user_agent: str
    accessed_at: str


class LinkService:
    def __init__(self):
        self.repository = LinkRepository()

        create_all_tables()

    async def create_link(self, link: str) -> str:
        short_link = rand_string(k=5)
        await self.repository.create_link(short_link, link)
        return short_link

    async def get_link(self, short_link: str) -> str | None:
        link = await self.repository.get_link(short_link)
        if link is None:
            return None
        return link.real_link

    async def record_link_usage(self, short_link: str, ip_address: str, user_agent: str) -> None:
        link = await self.repository.get_link(short_link)
        if link is not None:
            await self.repository.create_link_usage(link.id, ip_address, user_agent)

    async def get_link_statistics(self, short_link: str) -> list[LinkUsageData]:
        usage_records = await self.repository.get_link_statistics(short_link)
        return [
            LinkUsageData(
                id=record.id,
                link_id=record.link_id,
                ip_address=record.ip_address,
                user_agent=record.user_agent,
                accessed_at=record.accessed_at.isoformat() if record.accessed_at else None
            )
            for record in usage_records
        ]