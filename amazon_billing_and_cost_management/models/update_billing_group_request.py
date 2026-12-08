from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .computation_preference import ComputationPreference, ComputationPreferenceDict
from .enums.status_active import StatusActiveOrStr
from .update_billing_group_account_grouping import (
    UpdateBillingGroupAccountGrouping,
    UpdateBillingGroupAccountGroupingDict,
)


class UpdateBillingGroupRequest(SdkBaseModel):
    arn: str = Field(alias="Arn")
    """The Amazon Resource Name (ARN) of the billing group being updated."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the billing group. The names must be unique to each billing group."""

    status: Optional[StatusActiveOrStr] = Field(default=UNSET, alias="Status")
    """The status of the billing group. Only one of the valid values can be used."""

    computation_preference: Optional[ComputationPreference] = Field(default=UNSET, alias="ComputationPreference")
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the billing group."""

    account_grouping: Optional[UpdateBillingGroupAccountGrouping] = Field(default=UNSET, alias="AccountGrouping")


class UpdateBillingGroupRequestDict(TypedDict):
    arn: str
    name: NotRequired[str]
    status: NotRequired[StatusActiveOrStr]
    computation_preference: NotRequired[ComputationPreferenceDict]
    description: NotRequired[str]
    account_grouping: NotRequired[UpdateBillingGroupAccountGroupingDict]
