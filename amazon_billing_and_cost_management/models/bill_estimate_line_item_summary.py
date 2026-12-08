from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cost_amount import CostAmount, CostAmountDict
from .usage_quantity_result import UsageQuantityResult, UsageQuantityResultDict


class BillEstimateLineItemSummary(SdkBaseModel):
    service_code: str = Field(alias="serviceCode")
    """The Amazon Web Services service code associated with this line item."""

    usage_type: str = Field(alias="usageType")
    """The type of usage for this line item."""

    operation: str
    """The specific operation associated with this line item."""

    location: Optional[str] = UNSET
    """The location associated with this line item."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="availabilityZone")
    """The availability zone associated with this line item, if applicable."""

    id: Optional[str] = UNSET
    """The unique identifier of this line item."""

    line_item_id: Optional[str] = Field(default=UNSET, alias="lineItemId")
    """The line item identifier from the original bill."""

    line_item_type: Optional[str] = Field(default=UNSET, alias="lineItemType")
    """The type of this line item (e.g., Usage, Tax, Credit)."""

    payer_account_id: Optional[str] = Field(default=UNSET, alias="payerAccountId")
    """The Amazon Web Services account ID of the payer for this line item."""

    usage_account_id: Optional[str] = Field(default=UNSET, alias="usageAccountId")
    """The Amazon Web Services account ID associated with the usage for this line item."""

    estimated_usage_quantity: Optional[UsageQuantityResult] = Field(default=UNSET, alias="estimatedUsageQuantity")
    estimated_cost: Optional[CostAmount] = Field(default=UNSET, alias="estimatedCost")
    historical_usage_quantity: Optional[UsageQuantityResult] = Field(default=UNSET, alias="historicalUsageQuantity")
    historical_cost: Optional[CostAmount] = Field(default=UNSET, alias="historicalCost")
    savings_plan_arns: Optional[list[str]] = Field(default=UNSET, alias="savingsPlanArns")
    """The Amazon Resource Names (ARNs) of any Savings Plans applied to this line item."""


class BillEstimateLineItemSummaryDict(TypedDict):
    service_code: str
    usage_type: str
    operation: str
    location: NotRequired[str]
    availability_zone: NotRequired[str]
    id: NotRequired[str]
    line_item_id: NotRequired[str]
    line_item_type: NotRequired[str]
    payer_account_id: NotRequired[str]
    usage_account_id: NotRequired[str]
    estimated_usage_quantity: NotRequired[UsageQuantityResultDict]
    estimated_cost: NotRequired[CostAmountDict]
    historical_usage_quantity: NotRequired[UsageQuantityResultDict]
    historical_cost: NotRequired[CostAmountDict]
    savings_plan_arns: NotRequired[list[str]]
