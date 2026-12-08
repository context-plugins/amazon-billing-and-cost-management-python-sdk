from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GranularityGetSavingsPlansUtilizationRequest(str, Enum):
    """The granularity of the Amazon Web Services utillization data for your Savings Plans. The
    GetSavingsPlansUtilization operation supports only DAILY and MONTHLY granularities."""

    DAILY = "DAILY"
    MONTHLY = "MONTHLY"
    HOURLY = "HOURLY"

    __str__ = str.__str__


GranularityGetSavingsPlansUtilizationRequestOrStr: TypeAlias = Annotated[
    GranularityGetSavingsPlansUtilizationRequest | str,
    open_enum_validator(GranularityGetSavingsPlansUtilizationRequest),
]
