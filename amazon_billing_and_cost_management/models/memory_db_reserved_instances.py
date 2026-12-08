from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .memory_db_reserved_instances_configuration import (
    MemoryDbReservedInstancesConfiguration,
    MemoryDbReservedInstancesConfigurationDict,
)
from .reserved_instances_cost_calculation import ReservedInstancesCostCalculation, ReservedInstancesCostCalculationDict


class MemoryDbReservedInstances(SdkBaseModel):
    configuration: Optional[MemoryDbReservedInstancesConfiguration] = UNSET
    cost_calculation: Optional[ReservedInstancesCostCalculation] = Field(default=UNSET, alias="costCalculation")


class MemoryDbReservedInstancesDict(TypedDict):
    configuration: NotRequired[MemoryDbReservedInstancesConfigurationDict]
    cost_calculation: NotRequired[ReservedInstancesCostCalculationDict]
