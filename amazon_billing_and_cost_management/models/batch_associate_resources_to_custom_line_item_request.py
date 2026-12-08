from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_line_item_billing_period_range import (
    CustomLineItemBillingPeriodRange,
    CustomLineItemBillingPeriodRangeDict,
)


class BatchAssociateResourcesToCustomLineItemRequest(SdkBaseModel):
    target_arn: str = Field(alias="TargetArn")
    """A percentage custom line item ARN to associate the resources to."""

    resource_arns: list[str] = Field(alias="ResourceArns")
    """A list containing the ARNs of the resources to be associated."""

    billing_period_range: Optional[CustomLineItemBillingPeriodRange] = Field(default=UNSET, alias="BillingPeriodRange")


class BatchAssociateResourcesToCustomLineItemRequestDict(TypedDict):
    target_arn: str
    resource_arns: list[str]
    billing_period_range: NotRequired[CustomLineItemBillingPeriodRangeDict]
