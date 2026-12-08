from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .computation_preference import ComputationPreference, ComputationPreferenceDict
from .enums.billing_group_type import BillingGroupTypeOrStr
from .enums.status_billing_group_list_element import StatusBillingGroupListElementOrStr
from .list_billing_group_account_grouping import ListBillingGroupAccountGrouping, ListBillingGroupAccountGroupingDict


class BillingGroupListElement(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the billing group."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Number (ARN) that can be used to uniquely identify the billing group."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the billing group."""

    primary_account_id: Optional[str] = Field(default=UNSET, alias="PrimaryAccountId")
    """The account ID that serves as the main account in a billing group."""

    computation_preference: Optional[ComputationPreference] = Field(default=UNSET, alias="ComputationPreference")
    size: Optional[int] = Field(default=UNSET, alias="Size")
    """The number of accounts in the particular billing group."""

    creation_time: Optional[int] = Field(default=UNSET, alias="CreationTime")
    """The time when the billing group was created."""

    last_modified_time: Optional[int] = Field(default=UNSET, alias="LastModifiedTime")
    """The most recent time when the billing group was modified."""

    status: Optional[StatusBillingGroupListElementOrStr] = Field(default=UNSET, alias="Status")
    """The billing group status. Only one of the valid values can be used."""

    status_reason: Optional[str] = Field(default=UNSET, alias="StatusReason")
    """The reason why the billing group is in its current status."""

    account_grouping: Optional[ListBillingGroupAccountGrouping] = Field(default=UNSET, alias="AccountGrouping")
    billing_group_type: Optional[BillingGroupTypeOrStr] = Field(default=UNSET, alias="BillingGroupType")
    """The type of billing group."""


class BillingGroupListElementDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
    description: NotRequired[str]
    primary_account_id: NotRequired[str]
    computation_preference: NotRequired[ComputationPreferenceDict]
    size: NotRequired[int]
    creation_time: NotRequired[int]
    last_modified_time: NotRequired[int]
    status: NotRequired[StatusBillingGroupListElementOrStr]
    status_reason: NotRequired[str]
    account_grouping: NotRequired[ListBillingGroupAccountGroupingDict]
    billing_group_type: NotRequired[BillingGroupTypeOrStr]
