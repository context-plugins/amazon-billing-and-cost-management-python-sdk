from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ComputeSavingsPlansConfiguration(SdkBaseModel):
    account_scope: Optional[str] = Field(default=UNSET, alias="accountScope")
    """The account scope for which you want recommendations. Amazon Web Services calculates recommendations including
    the management account and member accounts if the value is set to PAYER. If the value is LINKED, recommendations are
    calculated for individual member accounts only."""

    term: Optional[str] = UNSET
    """The Savings Plans recommendation term in years."""

    payment_option: Optional[str] = Field(default=UNSET, alias="paymentOption")
    """The payment option for the commitment."""

    hourly_commitment: Optional[str] = Field(default=UNSET, alias="hourlyCommitment")
    """The hourly commitment for the Savings Plans type."""


class ComputeSavingsPlansConfigurationDict(TypedDict):
    account_scope: NotRequired[str]
    term: NotRequired[str]
    payment_option: NotRequired[str]
    hourly_commitment: NotRequired[str]
