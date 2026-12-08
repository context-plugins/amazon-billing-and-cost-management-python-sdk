from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_line_item_billing_period_range import (
    CustomLineItemBillingPeriodRange,
    CustomLineItemBillingPeriodRangeDict,
)
from .custom_line_item_charge_details import CustomLineItemChargeDetails, CustomLineItemChargeDetailsDict
from .enums.computation_rule_create_custom_line_item_request import ComputationRuleCreateCustomLineItemRequestOrStr
from .presentation_object import PresentationObject, PresentationObjectDict


class CreateCustomLineItemRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the custom line item."""

    description: str = Field(alias="Description")
    """The description of the custom line item. This is shown on the Bills page in association with the charge value."""

    billing_group_arn: str = Field(alias="BillingGroupArn")
    """The Amazon Resource Name (ARN) that references the billing group where the custom line item applies to."""

    billing_period_range: Optional[CustomLineItemBillingPeriodRange] = Field(default=UNSET, alias="BillingPeriodRange")
    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """A map that contains tag keys and tag values that are attached to a custom line item."""

    charge_details: CustomLineItemChargeDetails = Field(alias="ChargeDetails")
    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The Amazon Web Services account in which this custom line item will be applied to."""

    computation_rule: Optional[ComputationRuleCreateCustomLineItemRequestOrStr] = Field(
        default=UNSET, alias="ComputationRule"
    )
    """Specifies how the custom line item charges are computed."""

    presentation_details: Optional[PresentationObject] = Field(default=UNSET, alias="PresentationDetails")


class CreateCustomLineItemRequestDict(TypedDict):
    name: str
    description: str
    billing_group_arn: str
    billing_period_range: NotRequired[CustomLineItemBillingPeriodRangeDict]
    tags: NotRequired[dict[str, str]]
    charge_details: CustomLineItemChargeDetailsDict
    account_id: NotRequired[str]
    computation_rule: NotRequired[ComputationRuleCreateCustomLineItemRequestOrStr]
    presentation_details: NotRequired[PresentationObjectDict]
