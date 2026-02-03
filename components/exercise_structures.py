from dataclasses import dataclass, field
from typing import Optional, List

@dataclass
class raw_exercise:
    name: str
    tags: List[str]
    desc: str
    custom: bool
