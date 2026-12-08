from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SavingsPlansAmortizedCommitment(SdkBaseModel):
    amortized_recurring_commitment: Optional[str] = Field(default=UNSET, alias="AmortizedRecurringCommitment")
    """The amortized amount of your Savings Plans commitment that was purchased with either a Partial or a NoUpfront."""

    amortized_upfront_commitment: Optional[str] = Field(default=UNSET, alias="AmortizedUpfrontCommitment")
    """The amortized amount of your Savings Plans commitment that was purchased with an Upfront or PartialUpfront
    Savings Plans."""

    total_amortized_commitment: Optional[str] = Field(default=UNSET, alias="TotalAmortizedCommitment")
    """The total amortized amount of your Savings Plans commitment, regardless of your Savings Plans purchase method."""


class SavingsPlansAmortizedCommitmentDict(TypedDict):
    amortized_recurring_commitment: NotRequired[str]
    amortized_upfront_commitment: NotRequired[str]
    total_amortized_commitment: NotRequired[str]
