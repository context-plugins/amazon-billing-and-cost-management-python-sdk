from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GranularityGetCostAndUsageWithResourcesRequest(str, Enum):
    """Sets the Amazon Web Services cost granularity to MONTHLY, DAILY, or HOURLY. If Granularity isn't set, the
    response object doesn't include the Granularity, MONTHLY, DAILY, or HOURLY."""

    DAILY = "DAILY"
    MONTHLY = "MONTHLY"
    HOURLY = "HOURLY"

    __str__ = str.__str__


GranularityGetCostAndUsageWithResourcesRequestOrStr: TypeAlias = Annotated[
    GranularityGetCostAndUsageWithResourcesRequest | str,
    open_enum_validator(GranularityGetCostAndUsageWithResourcesRequest),
]
