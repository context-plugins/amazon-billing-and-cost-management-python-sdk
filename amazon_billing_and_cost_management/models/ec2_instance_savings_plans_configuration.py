from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Ec2InstanceSavingsPlansConfiguration(SdkBaseModel):
    account_scope: Optional[str] = Field(default=UNSET, alias="accountScope")
    """The account scope for which you want recommendations."""

    term: Optional[str] = UNSET
    """The Savings Plans recommendation term in years."""

    payment_option: Optional[str] = Field(default=UNSET, alias="paymentOption")
    """The payment option for the commitment."""

    hourly_commitment: Optional[str] = Field(default=UNSET, alias="hourlyCommitment")
    """The hourly commitment for the Savings Plans type."""

    instance_family: Optional[str] = Field(default=UNSET, alias="instanceFamily")
    """The instance family of the recommended Savings Plans."""

    savings_plans_region: Optional[str] = Field(default=UNSET, alias="savingsPlansRegion")
    """The Amazon Web Services Region of the commitment."""


class Ec2InstanceSavingsPlansConfigurationDict(TypedDict):
    account_scope: NotRequired[str]
    term: NotRequired[str]
    payment_option: NotRequired[str]
    hourly_commitment: NotRequired[str]
    instance_family: NotRequired[str]
    savings_plans_region: NotRequired[str]
