from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Frequency(str, Enum):
    """The frequency that anomaly notifications are sent. Notifications are sent either over email (for DAILY and WEEKLY
    frequencies) or SNS (for IMMEDIATE frequency). For more information, see Creating an Amazon SNS topic for anomaly
    notifications."""

    DAILY = "DAILY"
    IMMEDIATE = "IMMEDIATE"
    WEEKLY = "WEEKLY"

    __str__ = str.__str__


FrequencyOrStr: TypeAlias = Annotated[Frequency | str, open_enum_validator(Frequency)]
