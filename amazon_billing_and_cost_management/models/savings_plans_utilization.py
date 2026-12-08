from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SavingsPlansUtilization(SdkBaseModel):
    total_commitment: Optional[str] = Field(default=UNSET, alias="TotalCommitment")
    """The total amount of Savings Plans commitment that's been purchased in an account (or set of accounts)."""

    used_commitment: Optional[str] = Field(default=UNSET, alias="UsedCommitment")
    """The amount of your Savings Plans commitment that was consumed from Savings Plans eligible usage in a specific
    period."""

    unused_commitment: Optional[str] = Field(default=UNSET, alias="UnusedCommitment")
    """The amount of your Savings Plans commitment that wasn't consumed from Savings Plans eligible usage in a specific
    period."""

    utilization_percentage: Optional[str] = Field(default=UNSET, alias="UtilizationPercentage")
    """The amount of UsedCommitment divided by the TotalCommitment for your Savings Plans."""


class SavingsPlansUtilizationDict(TypedDict):
    total_commitment: NotRequired[str]
    used_commitment: NotRequired[str]
    unused_commitment: NotRequired[str]
    utilization_percentage: NotRequired[str]
