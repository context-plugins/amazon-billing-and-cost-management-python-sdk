from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class CreateSavingsPlanRequest(SdkBaseModel):
    savings_plan_offering_id: str = Field(alias="savingsPlanOfferingId")
    """The ID of the offering."""

    commitment: str
    """The hourly commitment, in the same currency of the savingsPlanOfferingId. This is a value between 0.001 and 1
    million. You cannot specify more than five digits after the decimal point."""

    upfront_payment_amount: Optional[str] = Field(default=UNSET, alias="upfrontPaymentAmount")
    """The up-front payment amount. This is a whole number between 50 and 99 percent of the total value of the Savings
    Plan. This parameter is only supported if the payment option is Partial Upfront."""

    purchase_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="purchaseTime")
    """The purchase time of the Savings Plan in UTC format (YYYY-MM-DDTHH:MM:SSZ)."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request."""

    tags: Optional[dict[str, str]] = UNSET
    """One or more tags."""


class CreateSavingsPlanRequestDict(TypedDict):
    savings_plan_offering_id: str
    commitment: str
    upfront_payment_amount: NotRequired[str]
    purchase_time: NotRequired[RFC3339DateTime]
    client_token: NotRequired[str]
    tags: NotRequired[dict[str, str]]
