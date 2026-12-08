from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .compute_savings_plans_configuration import ComputeSavingsPlansConfiguration, ComputeSavingsPlansConfigurationDict
from .savings_plans_cost_calculation import SavingsPlansCostCalculation, SavingsPlansCostCalculationDict


class ComputeSavingsPlans(SdkBaseModel):
    configuration: Optional[ComputeSavingsPlansConfiguration] = UNSET
    cost_calculation: Optional[SavingsPlansCostCalculation] = Field(default=UNSET, alias="costCalculation")


class ComputeSavingsPlansDict(TypedDict):
    configuration: NotRequired[ComputeSavingsPlansConfigurationDict]
    cost_calculation: NotRequired[SavingsPlansCostCalculationDict]
