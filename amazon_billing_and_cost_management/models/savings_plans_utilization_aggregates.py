from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .savings_plans_amortized_commitment import SavingsPlansAmortizedCommitment, SavingsPlansAmortizedCommitmentDict
from .savings_plans_savings import SavingsPlansSavings, SavingsPlansSavingsDict
from .savings_plans_utilization import SavingsPlansUtilization, SavingsPlansUtilizationDict


class SavingsPlansUtilizationAggregates(SdkBaseModel):
    utilization: SavingsPlansUtilization = Field(alias="Utilization")
    savings: Optional[SavingsPlansSavings] = Field(default=UNSET, alias="Savings")
    amortized_commitment: Optional[SavingsPlansAmortizedCommitment] = Field(default=UNSET, alias="AmortizedCommitment")


class SavingsPlansUtilizationAggregatesDict(TypedDict):
    utilization: SavingsPlansUtilizationDict
    savings: NotRequired[SavingsPlansSavingsDict]
    amortized_commitment: NotRequired[SavingsPlansAmortizedCommitmentDict]
