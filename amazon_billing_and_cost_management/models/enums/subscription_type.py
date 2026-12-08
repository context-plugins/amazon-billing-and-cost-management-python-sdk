from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SubscriptionType(str, Enum):
    """The type of notification that Amazon Web Services sends to a subscriber."""

    SNS = "SNS"
    EMAIL = "EMAIL"

    __str__ = str.__str__


SubscriptionTypeOrStr: TypeAlias = Annotated[SubscriptionType | str, open_enum_validator(SubscriptionType)]
