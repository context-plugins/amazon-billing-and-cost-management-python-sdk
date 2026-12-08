from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ec2_instance_configuration import Ec2InstanceConfiguration, Ec2InstanceConfigurationDict
from .resource_cost_calculation import ResourceCostCalculation, ResourceCostCalculationDict


class Ec2Instance(SdkBaseModel):
    configuration: Optional[Ec2InstanceConfiguration] = UNSET
    cost_calculation: Optional[ResourceCostCalculation] = Field(default=UNSET, alias="costCalculation")


class Ec2InstanceDict(TypedDict):
    configuration: NotRequired[Ec2InstanceConfigurationDict]
    cost_calculation: NotRequired[ResourceCostCalculationDict]
