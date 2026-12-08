from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .savings_plans_amortized_commitment import SavingsPlansAmortizedCommitment, SavingsPlansAmortizedCommitmentDict
from .savings_plans_savings import SavingsPlansSavings, SavingsPlansSavingsDict
from .savings_plans_utilization import SavingsPlansUtilization, SavingsPlansUtilizationDict


class SavingsPlansUtilizationDetail(SdkBaseModel):
    savings_plan_arn: Optional[str] = Field(default=UNSET, alias="SavingsPlanArn")
    """The unique Amazon Resource Name (ARN) for a particular Savings Plan."""

    attributes: Optional[dict[str, str]] = Field(default=UNSET, alias="Attributes")
    """The attribute that applies to a specific Dimension."""

    utilization: Optional[SavingsPlansUtilization] = Field(default=UNSET, alias="Utilization")
    savings: Optional[SavingsPlansSavings] = Field(default=UNSET, alias="Savings")
    amortized_commitment: Optional[SavingsPlansAmortizedCommitment] = Field(default=UNSET, alias="AmortizedCommitment")


class SavingsPlansUtilizationDetailDict(TypedDict):
    savings_plan_arn: NotRequired[str]
    attributes: NotRequired[dict[str, str]]
    utilization: NotRequired[SavingsPlansUtilizationDict]
    savings: NotRequired[SavingsPlansSavingsDict]
    amortized_commitment: NotRequired[SavingsPlansAmortizedCommitmentDict]
