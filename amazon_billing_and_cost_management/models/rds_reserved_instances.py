from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rds_reserved_instances_configuration import (
    RdsReservedInstancesConfiguration,
    RdsReservedInstancesConfigurationDict,
)
from .reserved_instances_cost_calculation import ReservedInstancesCostCalculation, ReservedInstancesCostCalculationDict


class RdsReservedInstances(SdkBaseModel):
    configuration: Optional[RdsReservedInstancesConfiguration] = UNSET
    cost_calculation: Optional[ReservedInstancesCostCalculation] = Field(default=UNSET, alias="costCalculation")


class RdsReservedInstancesDict(TypedDict):
    configuration: NotRequired[RdsReservedInstancesConfigurationDict]
    cost_calculation: NotRequired[ReservedInstancesCostCalculationDict]
