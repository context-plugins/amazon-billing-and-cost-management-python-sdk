from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .coverage_cost import CoverageCost, CoverageCostDict
from .coverage_hours import CoverageHours, CoverageHoursDict
from .coverage_normalized_units import CoverageNormalizedUnits, CoverageNormalizedUnitsDict


class Coverage(SdkBaseModel):
    coverage_hours: Optional[CoverageHours] = Field(default=UNSET, alias="CoverageHours")
    coverage_normalized_units: Optional[CoverageNormalizedUnits] = Field(default=UNSET, alias="CoverageNormalizedUnits")
    coverage_cost: Optional[CoverageCost] = Field(default=UNSET, alias="CoverageCost")


class CoverageDict(TypedDict):
    coverage_hours: NotRequired[CoverageHoursDict]
    coverage_normalized_units: NotRequired[CoverageNormalizedUnitsDict]
    coverage_cost: NotRequired[CoverageCostDict]
