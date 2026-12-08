from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FrequencyUpdateAnomalySubscriptionRequest(str, Enum):
    """The update to the frequency value that subscribers receive notifications."""

    DAILY = "DAILY"
    IMMEDIATE = "IMMEDIATE"
    WEEKLY = "WEEKLY"

    __str__ = str.__str__


FrequencyUpdateAnomalySubscriptionRequestOrStr: TypeAlias = Annotated[
    FrequencyUpdateAnomalySubscriptionRequest | str, open_enum_validator(FrequencyUpdateAnomalySubscriptionRequest)
]
