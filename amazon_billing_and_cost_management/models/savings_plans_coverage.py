from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .date_interval import DateInterval, DateIntervalDict
from .savings_plans_coverage_data import SavingsPlansCoverageData, SavingsPlansCoverageDataDict


class SavingsPlansCoverage(SdkBaseModel):
    attributes: Optional[dict[str, str]] = Field(default=UNSET, alias="Attributes")
    """The attribute that applies to a specific Dimension."""

    coverage: Optional[SavingsPlansCoverageData] = Field(default=UNSET, alias="Coverage")
    time_period: Optional[DateInterval] = Field(default=UNSET, alias="TimePeriod")


class SavingsPlansCoverageDict(TypedDict):
    attributes: NotRequired[dict[str, str]]
    coverage: NotRequired[SavingsPlansCoverageDataDict]
    time_period: NotRequired[DateIntervalDict]
