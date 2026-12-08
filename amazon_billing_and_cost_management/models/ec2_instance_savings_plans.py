from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ec2_instance_savings_plans_configuration import (
    Ec2InstanceSavingsPlansConfiguration,
    Ec2InstanceSavingsPlansConfigurationDict,
)
from .savings_plans_cost_calculation import SavingsPlansCostCalculation, SavingsPlansCostCalculationDict


class Ec2InstanceSavingsPlans(SdkBaseModel):
    configuration: Optional[Ec2InstanceSavingsPlansConfiguration] = UNSET
    cost_calculation: Optional[SavingsPlansCostCalculation] = Field(default=UNSET, alias="costCalculation")


class Ec2InstanceSavingsPlansDict(TypedDict):
    configuration: NotRequired[Ec2InstanceSavingsPlansConfigurationDict]
    cost_calculation: NotRequired[SavingsPlansCostCalculationDict]
