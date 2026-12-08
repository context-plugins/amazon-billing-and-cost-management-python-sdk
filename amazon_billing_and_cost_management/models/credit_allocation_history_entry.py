from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .amount import Amount, AmountDict


class CreditAllocationHistoryEntry(SdkBaseModel):
    credit_id: str = Field(alias="creditId")
    """The identifier of the credit that was applied."""

    credit_amount: Amount = Field(alias="creditAmount")
    description: Optional[str] = UNSET
    """A human-readable description of the credit allocation."""

    account_id: str = Field(alias="accountId")
    """The Amazon Web Services account the credit was applied to."""

    applied_service_name: str = Field(alias="appliedServiceName")
    """The Amazon Web Services service the credit was applied to."""

    billing_month: str = Field(alias="billingMonth")
    """The billing month of the application in YYYY-MM format."""

    is_estimated_bill: bool = Field(alias="isEstimatedBill")
    """true when the entry was applied to an in-flight bill that has not yet been finalized."""


class CreditAllocationHistoryEntryDict(TypedDict):
    credit_id: str
    credit_amount: AmountDict
    description: NotRequired[str]
    account_id: str
    applied_service_name: str
    billing_month: str
    is_estimated_bill: bool
