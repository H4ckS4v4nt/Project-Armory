from dataclasses import dataclass, field
from typing import Optional

@dataclass
class Config:
    domain: str
    catalog: str = "all"
    engine: str = "auto"
    searxng_host: str = "https://searx.be"
    pages: int = 10
    concurrency: int = 5
    delay_min: float = 2.0
    delay_max: float = 5.0
    timeout: int = 15
    proxy: Optional[str] = None
    output_file: Optional[str] = None
    output_format: str = "json"
    use_adsbot: bool = False
    extra_dorks: list = field(default_factory=list)
    exclude_patterns: list = field(default_factory=list)