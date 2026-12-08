from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .elasti_cache_reserved_instances_configuration import (
    ElastiCacheReservedInstancesConfiguration,
    ElastiCacheReservedInstancesConfigurationDict,
)
from .reserved_instances_cost_calculation import ReservedInstancesCostCalculation, ReservedInstancesCostCalculationDict


class ElastiCacheReservedInstances(SdkBaseModel):
    configuration: Optional[ElastiCacheReservedInstancesConfiguration] = UNSET
    cost_calculation: Optional[ReservedInstancesCostCalculation] = Field(default=UNSET, alias="costCalculation")


class ElastiCacheReservedInstancesDict(TypedDict):
    configuration: NotRequired[ElastiCacheReservedInstancesConfigurationDict]
    cost_calculation: NotRequired[ReservedInstancesCostCalculationDict]
