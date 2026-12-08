from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cost_amount import CostAmount, CostAmountDict
from .enums.purchase_agreement_type import PurchaseAgreementTypeOrStr


class BillEstimateCommitmentSummary(SdkBaseModel):
    id: Optional[str] = UNSET
    """The unique identifier of the commitment."""

    purchase_agreement_type: Optional[PurchaseAgreementTypeOrStr] = Field(default=UNSET, alias="purchaseAgreementType")
    """The type of purchase agreement (e.g., Reserved Instance, Savings Plan)."""

    offering_id: Optional[str] = Field(default=UNSET, alias="offeringId")
    """The identifier of the specific offering associated with this commitment."""

    usage_account_id: Optional[str] = Field(default=UNSET, alias="usageAccountId")
    """The Amazon Web Services account ID associated with this commitment."""

    region: Optional[str] = UNSET
    """The Amazon Web Services region associated with this commitment."""

    term_length: Optional[str] = Field(default=UNSET, alias="termLength")
    """The length of the commitment term."""

    payment_option: Optional[str] = Field(default=UNSET, alias="paymentOption")
    """The payment option chosen for this commitment (e.g., All Upfront, Partial Upfront, No Upfront)."""

    upfront_payment: Optional[CostAmount] = Field(default=UNSET, alias="upfrontPayment")
    monthly_payment: Optional[CostAmount] = Field(default=UNSET, alias="monthlyPayment")


class BillEstimateCommitmentSummaryDict(TypedDict):
    id: NotRequired[str]
    purchase_agreement_type: NotRequired[PurchaseAgreementTypeOrStr]
    offering_id: NotRequired[str]
    usage_account_id: NotRequired[str]
    region: NotRequired[str]
    term_length: NotRequired[str]
    payment_option: NotRequired[str]
    upfront_payment: NotRequired[CostAmountDict]
    monthly_payment: NotRequired[CostAmountDict]
