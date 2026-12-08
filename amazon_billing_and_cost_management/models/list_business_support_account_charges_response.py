from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .business_support_account_charge import BusinessSupportAccountCharge, BusinessSupportAccountChargeDict


class ListBusinessSupportAccountChargesResponse(SdkBaseModel):
    billing_month: str = Field(alias="billingMonth")
    """The billing month for the returned charges, in YYYY-MM format."""

    is_estimated: bool = Field(alias="isEstimated")
    """Specifies whether the Support charge amount is estimated. When false, the charge amount is finalized."""

    total_support_charge: str = Field(alias="totalSupportCharge")
    """The total Business Support charge amount for all accounts in the billing month."""

    total_support_eligible_spend: str = Field(alias="totalSupportEligibleSpend")
    """The total Support-eligible spend from all accounts in the billing month. This includes eligible spend from usage
    of Amazon Web Services."""

    account_count: int = Field(alias="accountCount")
    """The total number of linked accounts with Business Support charges in the billing month."""

    account_charges: list[BusinessSupportAccountCharge] = Field(alias="accountCharges")
    """The list of Business Support charges per linked account."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token for the next page of results."""


class ListBusinessSupportAccountChargesResponseDict(TypedDict):
    billing_month: str
    is_estimated: bool
    total_support_charge: str
    total_support_eligible_spend: str
    account_count: int
    account_charges: list[BusinessSupportAccountChargeDict]
    next_token: NotRequired[str]
