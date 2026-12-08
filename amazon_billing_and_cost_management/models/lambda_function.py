from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lambda_function_configuration import LambdaFunctionConfiguration, LambdaFunctionConfigurationDict
from .resource_cost_calculation import ResourceCostCalculation, ResourceCostCalculationDict


class LambdaFunction(SdkBaseModel):
    configuration: Optional[LambdaFunctionConfiguration] = UNSET
    cost_calculation: Optional[ResourceCostCalculation] = Field(default=UNSET, alias="costCalculation")


class LambdaFunctionDict(TypedDict):
    configuration: NotRequired[LambdaFunctionConfigurationDict]
    cost_calculation: NotRequired[ResourceCostCalculationDict]
