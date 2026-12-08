from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.computation_rule_custom_line_item_version_list_element import (
    ComputationRuleCustomLineItemVersionListElementOrStr,
)
from .enums.currency_code_custom_line_item_version_list_element import CurrencyCodeCustomLineItemVersionListElementOrStr
from .list_custom_line_item_charge_details import ListCustomLineItemChargeDetails, ListCustomLineItemChargeDetailsDict
from .presentation_object import PresentationObject, PresentationObjectDict


class CustomLineItemVersionListElement(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the custom line item."""

    charge_details: Optional[ListCustomLineItemChargeDetails] = Field(default=UNSET, alias="ChargeDetails")
    currency_code: Optional[CurrencyCodeCustomLineItemVersionListElementOrStr] = Field(
        default=UNSET, alias="CurrencyCode"
    )
    """The charge value currency of the custom line item."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the custom line item."""

    product_code: Optional[str] = Field(default=UNSET, alias="ProductCode")
    """The product code that’s associated with the custom line item."""

    billing_group_arn: Optional[str] = Field(default=UNSET, alias="BillingGroupArn")
    """The Amazon Resource Name (ARN) of the billing group that the custom line item applies to."""

    creation_time: Optional[int] = Field(default=UNSET, alias="CreationTime")
    """The time when the custom line item version was created."""

    last_modified_time: Optional[int] = Field(default=UNSET, alias="LastModifiedTime")
    """The most recent time that the custom line item version was modified."""

    association_size: Optional[int] = Field(default=UNSET, alias="AssociationSize")
    """The number of resources that are associated with the custom line item."""

    start_billing_period: Optional[str] = Field(default=UNSET, alias="StartBillingPeriod")
    """The start billing period of the custom line item version."""

    end_billing_period: Optional[str] = Field(default=UNSET, alias="EndBillingPeriod")
    """The end billing period of the custom line item version."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """A list of custom line item Amazon Resource Names (ARNs) to retrieve information."""

    start_time: Optional[int] = Field(default=UNSET, alias="StartTime")
    """The inclusive start time."""

    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The Amazon Web Services account in which this custom line item will be applied to."""

    computation_rule: Optional[ComputationRuleCustomLineItemVersionListElementOrStr] = Field(
        default=UNSET, alias="ComputationRule"
    )
    """The computation rule for a specific version of a custom line item, determining how charges are computed and
    reflected in the bill."""

    presentation_details: Optional[PresentationObject] = Field(default=UNSET, alias="PresentationDetails")


class CustomLineItemVersionListElementDict(TypedDict):
    name: NotRequired[str]
    charge_details: NotRequired[ListCustomLineItemChargeDetailsDict]
    currency_code: NotRequired[CurrencyCodeCustomLineItemVersionListElementOrStr]
    description: NotRequired[str]
    product_code: NotRequired[str]
    billing_group_arn: NotRequired[str]
    creation_time: NotRequired[int]
    last_modified_time: NotRequired[int]
    association_size: NotRequired[int]
    start_billing_period: NotRequired[str]
    end_billing_period: NotRequired[str]
    arn: NotRequired[str]
    start_time: NotRequired[int]
    account_id: NotRequired[str]
    computation_rule: NotRequired[ComputationRuleCustomLineItemVersionListElementOrStr]
    presentation_details: NotRequired[PresentationObjectDict]
