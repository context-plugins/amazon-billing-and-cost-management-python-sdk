from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .nat_gateway_configuration import NatGatewayConfiguration, NatGatewayConfigurationDict
from .resource_cost_calculation import ResourceCostCalculation, ResourceCostCalculationDict


class NatGateway(SdkBaseModel):
    configuration: Optional[NatGatewayConfiguration] = UNSET
    cost_calculation: Optional[ResourceCostCalculation] = Field(default=UNSET, alias="costCalculation")


class NatGatewayDict(TypedDict):
    configuration: NotRequired[NatGatewayConfigurationDict]
    cost_calculation: NotRequired[ResourceCostCalculationDict]
