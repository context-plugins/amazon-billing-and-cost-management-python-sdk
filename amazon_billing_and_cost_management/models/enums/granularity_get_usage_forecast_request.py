from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GranularityGetUsageForecastRequest(str, Enum):
    """How granular you want the forecast to be. You can get 3 months of DAILY forecasts or 18 months of MONTHLY
    forecasts. The GetUsageForecast operation supports only DAILY and MONTHLY granularities."""

    DAILY = "DAILY"
    MONTHLY = "MONTHLY"
    HOURLY = "HOURLY"

    __str__ = str.__str__


GranularityGetUsageForecastRequestOrStr: TypeAlias = Annotated[
    GranularityGetUsageForecastRequest | str, open_enum_validator(GranularityGetUsageForecastRequest)
]
