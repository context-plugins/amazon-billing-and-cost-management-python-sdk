from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.allocation_strategy import AllocationStrategyOrStr
from .enums.type_aws_cost_explorer_service_recommendations_api import TypeAwsCostExplorerServiceRecommendationsApiOrStr
from .instance_configuration import InstanceConfiguration, InstanceConfigurationDict
from .mixed_instance_configuration import MixedInstanceConfiguration, MixedInstanceConfigurationDict


class Ec2AutoScalingGroupConfiguration(SdkBaseModel):
    instance: Optional[InstanceConfiguration] = UNSET
    mixed_instances: Optional[list[MixedInstanceConfiguration]] = Field(default=UNSET, alias="mixedInstances")
    """A list of instance types for an EC2 Auto Scaling group with mixed instance types."""

    type_: Optional[TypeAwsCostExplorerServiceRecommendationsApiOrStr] = Field(default=UNSET, alias="type")
    """The type of EC2 Auto Scaling group, showing whether it consists of a single instance type or mixed instance
    types."""

    allocation_strategy: Optional[AllocationStrategyOrStr] = Field(default=UNSET, alias="allocationStrategy")
    """The strategy used for allocating instances, based on a predefined priority order or based on the lowest available
    price."""


class Ec2AutoScalingGroupConfigurationDict(TypedDict):
    instance: NotRequired[InstanceConfigurationDict]
    mixed_instances: NotRequired[list[MixedInstanceConfigurationDict]]
    type_: NotRequired[TypeAwsCostExplorerServiceRecommendationsApiOrStr]
    allocation_strategy: NotRequired[AllocationStrategyOrStr]
