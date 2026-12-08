from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ThresholdType(str, Enum):
    """The type of threshold for a notification. For ABSOLUTE_VALUE thresholds, Amazon Web Services notifies you when
    you go over or are forecasted to go over your total cost threshold. For PERCENTAGE thresholds, Amazon Web Services
    notifies you when you go over or are forecasted to go over a certain percentage of your forecasted spend. For
    example, if you have a budget for 200 dollars and you have a PERCENTAGE threshold of 80%, Amazon Web Services
    notifies you when you go over 160 dollars."""

    PERCENTAGE = "PERCENTAGE"
    ABSOLUTE_VALUE = "ABSOLUTE_VALUE"

    __str__ = str.__str__


ThresholdTypeOrStr: TypeAlias = Annotated[ThresholdType | str, open_enum_validator(ThresholdType)]
