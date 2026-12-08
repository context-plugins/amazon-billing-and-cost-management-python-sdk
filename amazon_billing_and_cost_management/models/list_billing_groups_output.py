from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .billing_group_list_element import BillingGroupListElement, BillingGroupListElementDict


class ListBillingGroupsOutput(SdkBaseModel):
    billing_groups: Optional[list[BillingGroupListElement]] = Field(default=UNSET, alias="BillingGroups")
    """A list of BillingGroupListElement retrieved."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token that's used on subsequent calls to get billing groups."""


class ListBillingGroupsOutputDict(TypedDict):
    billing_groups: NotRequired[list[BillingGroupListElementDict]]
    next_token: NotRequired[str]
