from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CoverageHours(SdkBaseModel):
    on_demand_hours: Optional[str] = Field(default=UNSET, alias="OnDemandHours")
    """The number of instance running hours that On-Demand Instances covered."""

    reserved_hours: Optional[str] = Field(default=UNSET, alias="ReservedHours")
    """The number of instance running hours that reservations covered."""

    total_running_hours: Optional[str] = Field(default=UNSET, alias="TotalRunningHours")
    """The total instance usage, in hours."""

    coverage_hours_percentage: Optional[str] = Field(default=UNSET, alias="CoverageHoursPercentage")
    """The percentage of instance hours that a reservation covered."""


class CoverageHoursDict(TypedDict):
    on_demand_hours: NotRequired[str]
    reserved_hours: NotRequired[str]
    total_running_hours: NotRequired[str]
    coverage_hours_percentage: NotRequired[str]
