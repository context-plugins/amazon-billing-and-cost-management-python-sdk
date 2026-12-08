from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.computation_rule import ComputationRuleOrStr
from .enums.currency_code import CurrencyCodeOrStr
from .list_custom_line_item_charge_details import ListCustomLineItemChargeDetails, ListCustomLineItemChargeDetailsDict
from .presentation_object import PresentationObject, PresentationObjectDict


class CustomLineItemListElement(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Names (ARNs) for custom line items."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The custom line item's name."""

    charge_details: Optional[ListCustomLineItemChargeDetails] = Field(default=UNSET, alias="ChargeDetails")
    currency_code: Optional[CurrencyCodeOrStr] = Field(default=UNSET, alias="CurrencyCode")
    """The custom line item's charge value currency. Only one of the valid values can be used."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The custom line item's description. This is shown on the Bills page in association with the charge value."""

    product_code: Optional[str] = Field(default=UNSET, alias="ProductCode")
    """The product code that's associated with the custom line item."""

    billing_group_arn: Optional[str] = Field(default=UNSET, alias="BillingGroupArn")
    """The Amazon Resource Name (ARN) that references the billing group where the custom line item applies to."""

    creation_time: Optional[int] = Field(default=UNSET, alias="CreationTime")
    """The time created."""

    last_modified_time: Optional[int] = Field(default=UNSET, alias="LastModifiedTime")
    """The most recent time when the custom line item was modified."""

    association_size: Optional[int] = Field(default=UNSET, alias="AssociationSize")
    """The number of resources that are associated to the custom line item."""

    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The Amazon Web Services account in which this custom line item will be applied to."""

    computation_rule: Optional[ComputationRuleOrStr] = Field(default=UNSET, alias="ComputationRule")
    """The computation rule that determines how the custom line item charges are computed and reflected in the bill."""

    presentation_details: Optional[PresentationObject] = Field(default=UNSET, alias="PresentationDetails")


class CustomLineItemListElementDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    charge_details: NotRequired[ListCustomLineItemChargeDetailsDict]
    currency_code: NotRequired[CurrencyCodeOrStr]
    description: NotRequired[str]
    product_code: NotRequired[str]
    billing_group_arn: NotRequired[str]
    creation_time: NotRequired[int]
    last_modified_time: NotRequired[int]
    association_size: NotRequired[int]
    account_id: NotRequired[str]
    computation_rule: NotRequired[ComputationRuleOrStr]
    presentation_details: NotRequired[PresentationObjectDict]
