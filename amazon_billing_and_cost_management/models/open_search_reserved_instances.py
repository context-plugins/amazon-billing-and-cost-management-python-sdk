from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .open_search_reserved_instances_configuration import (
    OpenSearchReservedInstancesConfiguration,
    OpenSearchReservedInstancesConfigurationDict,
)
from .reserved_instances_cost_calculation import ReservedInstancesCostCalculation, ReservedInstancesCostCalculationDict


class OpenSearchReservedInstances(SdkBaseModel):
    configuration: Optional[OpenSearchReservedInstancesConfiguration] = UNSET
    cost_calculation: Optional[ReservedInstancesCostCalculation] = Field(default=UNSET, alias="costCalculation")


class OpenSearchReservedInstancesDict(TypedDict):
    configuration: NotRequired[OpenSearchReservedInstancesConfigurationDict]
    cost_calculation: NotRequired[ReservedInstancesCostCalculationDict]
