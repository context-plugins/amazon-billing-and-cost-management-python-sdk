from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .redshift_reserved_instances_configuration import (
    RedshiftReservedInstancesConfiguration,
    RedshiftReservedInstancesConfigurationDict,
)
from .reserved_instances_cost_calculation import ReservedInstancesCostCalculation, ReservedInstancesCostCalculationDict


class RedshiftReservedInstances(SdkBaseModel):
    configuration: Optional[RedshiftReservedInstancesConfiguration] = UNSET
    cost_calculation: Optional[ReservedInstancesCostCalculation] = Field(default=UNSET, alias="costCalculation")


class RedshiftReservedInstancesDict(TypedDict):
    configuration: NotRequired[RedshiftReservedInstancesConfigurationDict]
    cost_calculation: NotRequired[ReservedInstancesCostCalculationDict]
