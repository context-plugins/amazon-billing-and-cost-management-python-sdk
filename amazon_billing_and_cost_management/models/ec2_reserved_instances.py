from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ec2_reserved_instances_configuration import (
    Ec2ReservedInstancesConfiguration,
    Ec2ReservedInstancesConfigurationDict,
)
from .reserved_instances_cost_calculation import ReservedInstancesCostCalculation, ReservedInstancesCostCalculationDict


class Ec2ReservedInstances(SdkBaseModel):
    configuration: Optional[Ec2ReservedInstancesConfiguration] = UNSET
    cost_calculation: Optional[ReservedInstancesCostCalculation] = Field(default=UNSET, alias="costCalculation")


class Ec2ReservedInstancesDict(TypedDict):
    configuration: NotRequired[Ec2ReservedInstancesConfigurationDict]
    cost_calculation: NotRequired[ReservedInstancesCostCalculationDict]
