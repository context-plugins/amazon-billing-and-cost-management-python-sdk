from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_grouping import AccountGrouping, AccountGroupingDict
from .computation_preference import ComputationPreference, ComputationPreferenceDict


class CreateBillingGroupRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The billing group name. The names must be unique."""

    account_grouping: AccountGrouping = Field(alias="AccountGrouping")
    computation_preference: ComputationPreference = Field(alias="ComputationPreference")
    primary_account_id: Optional[str] = Field(default=UNSET, alias="PrimaryAccountId")
    """The account ID that serves as the main account in a billing group."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the billing group."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """A map that contains tag keys and tag values that are attached to a billing group. This feature isn't available
    during the beta."""


class CreateBillingGroupRequestDict(TypedDict):
    name: str
    account_grouping: AccountGroupingDict
    computation_preference: ComputationPreferenceDict
    primary_account_id: NotRequired[str]
    description: NotRequired[str]
    tags: NotRequired[dict[str, str]]
