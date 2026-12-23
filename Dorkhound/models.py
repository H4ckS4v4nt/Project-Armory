#represents a search result, store its information in a structured object, automatically generates a timestamp and provide a way to convert the object into a dictionary

from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone

@dataclass
class Result:
    url: str
    title: str
    snippet: str
    engine: str
    dork: str
    domain: str
    timestamp: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())

    def to_dict(self):
        return asdict(self)