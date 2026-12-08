from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_custom_line_item_charge_details import ListCustomLineItemChargeDetails, ListCustomLineItemChargeDetailsDict


class UpdateCustomLineItemOutput(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The ARN of the successfully updated custom line item."""

    billing_group_arn: Optional[str] = Field(default=UNSET, alias="BillingGroupArn")
    """The ARN of the billing group that the custom line item is applied to."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the successfully updated custom line item."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the successfully updated custom line item."""

    charge_details: Optional[ListCustomLineItemChargeDetails] = Field(default=UNSET, alias="ChargeDetails")
    last_modified_time: Optional[int] = Field(default=UNSET, alias="LastModifiedTime")
    """The most recent time when the custom line item was modified."""

    association_size: Optional[int] = Field(default=UNSET, alias="AssociationSize")
    """The number of resources that are associated to the custom line item."""


class UpdateCustomLineItemOutputDict(TypedDict):
    arn: NotRequired[str]
    billing_group_arn: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    charge_details: NotRequired[ListCustomLineItemChargeDetailsDict]
    last_modified_time: NotRequired[int]
    association_size: NotRequired[int]
