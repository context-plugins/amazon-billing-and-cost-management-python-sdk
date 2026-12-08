from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CostOptimizationHubTimePeriod(SdkBaseModel):
    start: str
    """The beginning of the time period (inclusive). Specify the date in ISO 8601 format, such as 2024-01-01."""

    end: str
    """The end of the time period (exclusive). Specify the date in ISO 8601 format, such as 2024-12-31."""


class CostOptimizationHubTimePeriodDict(TypedDict):
    start: str
    end: str
