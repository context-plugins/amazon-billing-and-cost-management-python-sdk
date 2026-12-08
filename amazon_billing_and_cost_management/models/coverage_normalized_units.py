from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CoverageNormalizedUnits(SdkBaseModel):
    on_demand_normalized_units: Optional[str] = Field(default=UNSET, alias="OnDemandNormalizedUnits")
    """The number of normalized units that are covered by On-Demand Instances instead of a reservation."""

    reserved_normalized_units: Optional[str] = Field(default=UNSET, alias="ReservedNormalizedUnits")
    """The number of normalized units that a reservation covers."""

    total_running_normalized_units: Optional[str] = Field(default=UNSET, alias="TotalRunningNormalizedUnits")
    """The total number of normalized units that you used."""

    coverage_normalized_units_percentage: Optional[str] = Field(
        default=UNSET, alias="CoverageNormalizedUnitsPercentage"
    )
    """The percentage of your used instance normalized units that a reservation covers."""


class CoverageNormalizedUnitsDict(TypedDict):
    on_demand_normalized_units: NotRequired[str]
    reserved_normalized_units: NotRequired[str]
    total_running_normalized_units: NotRequired[str]
    coverage_normalized_units_percentage: NotRequired[str]
