from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_cost_calculation import ResourceCostCalculation, ResourceCostCalculationDict


class SageMakerEndpoint(SdkBaseModel):
    cost_calculation: Optional[ResourceCostCalculation] = Field(default=UNSET, alias="costCalculation")


class SageMakerEndpointDict(TypedDict):
    cost_calculation: NotRequired[ResourceCostCalculationDict]
