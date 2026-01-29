from dataclasses import dataclass, field
from typing import Optional, List

@dataclass
class exercise:
    name: str
    sets: Optional[int]
    reps: Optional[int]

@dataclass
class scheduled:
    days_of_week: str
    time: str
    is_recurring: bool
    is_active: bool

@dataclass
class notifications:
    enabled: bool
    minutes_before: int


@dataclass
class workout:
    name: str
    id: int = 0
    exercises: List[exercise] = field(default_factory=list)
    schedule: Optional[scheduled] = None
    notification: Optional[notifications] = None
