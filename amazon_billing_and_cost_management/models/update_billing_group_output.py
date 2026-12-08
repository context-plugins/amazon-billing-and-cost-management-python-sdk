from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_active import StatusActiveOrStr
from .update_billing_group_account_grouping import (
    UpdateBillingGroupAccountGrouping,
    UpdateBillingGroupAccountGroupingDict,
)


class UpdateBillingGroupOutput(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the billing group that was updated."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the billing group. The names must be unique to each billing group."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the billing group."""

    primary_account_id: Optional[str] = Field(default=UNSET, alias="PrimaryAccountId")
    """The account ID that serves as the main account in a billing group."""

    pricing_plan_arn: Optional[str] = Field(default=UNSET, alias="PricingPlanArn")
    """The Amazon Resource Name (ARN) of the pricing plan to compute Amazon Web Services charges for the billing
    group."""

    size: Optional[int] = Field(default=UNSET, alias="Size")
    """The number of accounts in the particular billing group."""

    last_modified_time: Optional[int] = Field(default=UNSET, alias="LastModifiedTime")
    """The most recent time when the billing group was modified."""

    status: Optional[StatusActiveOrStr] = Field(default=UNSET, alias="Status")
    """The status of the billing group. Only one of the valid values can be used."""

    status_reason: Optional[str] = Field(default=UNSET, alias="StatusReason")
    """The reason why the billing group is in its current status."""

    account_grouping: Optional[UpdateBillingGroupAccountGrouping] = Field(default=UNSET, alias="AccountGrouping")


class UpdateBillingGroupOutputDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    primary_account_id: NotRequired[str]
    pricing_plan_arn: NotRequired[str]
    size: NotRequired[int]
    last_modified_time: NotRequired[int]
    status: NotRequired[StatusActiveOrStr]
    status_reason: NotRequired[str]
    account_grouping: NotRequired[UpdateBillingGroupAccountGroupingDict]
