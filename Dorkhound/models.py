from dataclasses import dataclass, field, asdict
from datetime import datetime

@dataclass
class Result:
    url: str
    title: str
    snippet: str
    engine: str
    dork: str
    domain: str
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat())

    def to_dict(self):
        return asdict(self)