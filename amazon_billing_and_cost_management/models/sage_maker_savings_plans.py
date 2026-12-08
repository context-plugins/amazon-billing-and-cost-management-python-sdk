from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sage_maker_savings_plans_configuration import (
    SageMakerSavingsPlansConfiguration,
    SageMakerSavingsPlansConfigurationDict,
)
from .savings_plans_cost_calculation import SavingsPlansCostCalculation, SavingsPlansCostCalculationDict


class SageMakerSavingsPlans(SdkBaseModel):
    configuration: Optional[SageMakerSavingsPlansConfiguration] = UNSET
    cost_calculation: Optional[SavingsPlansCostCalculation] = Field(default=UNSET, alias="costCalculation")


class SageMakerSavingsPlansDict(TypedDict):
    configuration: NotRequired[SageMakerSavingsPlansConfigurationDict]
    cost_calculation: NotRequired[SavingsPlansCostCalculationDict]
