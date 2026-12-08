from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ecs_service_configuration import EcsServiceConfiguration, EcsServiceConfigurationDict
from .resource_cost_calculation import ResourceCostCalculation, ResourceCostCalculationDict


class EcsService(SdkBaseModel):
    configuration: Optional[EcsServiceConfiguration] = UNSET
    cost_calculation: Optional[ResourceCostCalculation] = Field(default=UNSET, alias="costCalculation")


class EcsServiceDict(TypedDict):
    configuration: NotRequired[EcsServiceConfigurationDict]
    cost_calculation: NotRequired[ResourceCostCalculationDict]
