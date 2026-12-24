
import aiohttp

from ..models import Result
from ..config import Config
from .base import SearchEngine


class GoogleEngine(SearchEngine):
    """Google search engine integration for DorkHound."""

    def __init__(self, config: Config):
        super().__init__(config)

    async def search(
        self,
        query: str,
        page: int = 0,
    ) -> list[Result]:
        """Execute a search and return normalized results."""

        if page < 0:
            raise ValueError("Page number cannot be negative")

        session = await self.get_session()

        # Provider-specific API endpoint and parameters.
        params = {
            "q": query,
            "page": page,
        }

        try:
            async with session.get(
                self.config.google_api_endpoint,
                params=params,
                headers={
                    "User-Agent": "DorkHound/0.1.0",
                    "Accept": "application/json",
                },
            ) as response:

                if response.status == 429:
                    raise RuntimeError(
                        "Search provider rate limit reached. "
                        "Respect the provider's Retry-After instructions."
                    )

                response.raise_for_status()

                data = await response.json()

        except aiohttp.ClientResponseError:
            raise

        except aiohttp.ClientError as exc:
            raise RuntimeError(
                f"Search request failed: {exc}"
            ) from exc

        except TimeoutError as exc:
            raise RuntimeError(
                "Search request timed out"
            ) from exc

        return self._parse(data, query)

    def _parse(
        self,
        data: dict,
        dork: str,
    ) -> list[Result]:
        """Convert provider response data into Result objects."""

        results = []

        for item in data.get("items", []):

            url = item.get("link")
            title = item.get("title")
            snippet = item.get("snippet", "")

            if not url or not title:
                continue

            results.append(
                Result(
                    url=url,
                    title=title,
                    snippet=snippet,
                    engine="google",
                    dork=dork,
                    domain=self.config.domain,
                )
            )

        return results
