import abc
import aiohttp

from ..models import Result
from ..config import Config


class SearchEngine(abc.ABC):
    """Base class for all DorkHound search engines."""

    def __init__(self, config: Config):
        self.config = config
        self._session: aiohttp.ClientSession | None = None

    async def get_session(self) -> aiohttp.ClientSession:
        if self._session is None or self._session.closed:
            timeout = aiohttp.ClientTimeout(
                total=self.config.timeout
            )

            self._session = aiohttp.ClientSession(
                timeout=timeout,
            )

        return self._session

    async def close(self):
        if self._session and not self._session.closed:
            await self._session.close()

    async def __aenter__(self):
        await self.get_session()
        return self

    async def __aexit__(self, exc_type, exc, tb):
        await self.close()

    @abc.abstractmethod
    async def search(
        self,
        query: str,
        page: int = 0,
    ) -> list[Result]:
        ...