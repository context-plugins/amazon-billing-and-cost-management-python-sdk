from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .milestone_based_investment import MilestoneBasedInvestment, MilestoneBasedInvestmentDict
from .outcome_based_investment import OutcomeBasedInvestment, OutcomeBasedInvestmentDict


class Investment(SdkBaseModel):
    """Exactly one member is set."""

    milestone_based_investment: Optional[MilestoneBasedInvestment] = Field(
        default=UNSET, alias="milestoneBasedInvestment"
    )
    outcome_based_investment: Optional[OutcomeBasedInvestment] = Field(default=UNSET, alias="outcomeBasedInvestment")


class InvestmentDict(TypedDict):
    milestone_based_investment: NotRequired[MilestoneBasedInvestmentDict]
    outcome_based_investment: NotRequired[OutcomeBasedInvestmentDict]
