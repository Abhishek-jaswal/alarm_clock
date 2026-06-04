from dataclasses import dataclass
from datetime import time


@dataclass
class Alarm:
    id: int
    alarm_time: time
    triggered: bool = False