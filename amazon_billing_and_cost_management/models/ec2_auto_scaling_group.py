from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ec2_auto_scaling_group_configuration import Ec2AutoScalingGroupConfiguration, Ec2AutoScalingGroupConfigurationDict
from .resource_cost_calculation import ResourceCostCalculation, ResourceCostCalculationDict


class Ec2AutoScalingGroup(SdkBaseModel):
    configuration: Optional[Ec2AutoScalingGroupConfiguration] = UNSET
    cost_calculation: Optional[ResourceCostCalculation] = Field(default=UNSET, alias="costCalculation")


class Ec2AutoScalingGroupDict(TypedDict):
    configuration: NotRequired[Ec2AutoScalingGroupConfigurationDict]
    cost_calculation: NotRequired[ResourceCostCalculationDict]
