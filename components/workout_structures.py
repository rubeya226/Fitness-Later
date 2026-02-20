from dataclasses import dataclass, field
from typing import Optional, List

@dataclass
class planned_exercise:
    name: str
    tags: List[str]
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
class logged_exercise: 
    name: str
    sets_completed: int

@dataclass
class logged_workout_entry:
    date: str
    exercises: List[logged_exercise]


@dataclass
class workout:
    name: str
    id: int = 0
    exercises: List[planned_exercise] = field(default_factory=list)
    date_logged: Optional[List[str]] = field(default_factory=list)
    schedule: Optional[scheduled] = None
    notification: Optional[notifications] = None
    logged_workouts: Optional[List[logged_workout_entry]] = field(default_factory=list)
