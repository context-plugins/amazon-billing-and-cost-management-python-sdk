from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .billingconductor_string_search import BillingconductorStringSearch, BillingconductorStringSearchDict
from .enums.billing_group_type_list_billing_groups_filter import BillingGroupTypeListBillingGroupsFilterOrStr
from .enums.status_list_billing_groups_filter import StatusListBillingGroupsFilterOrStr


class ListBillingGroupsFilter(SdkBaseModel):
    arns: Optional[list[str]] = Field(default=UNSET, alias="Arns")
    """The list of billing group Amazon Resource Names (ARNs) to retrieve information."""

    pricing_plan: Optional[str] = Field(default=UNSET, alias="PricingPlan")
    """The pricing plan Amazon Resource Names (ARNs) to retrieve information."""

    statuses: Optional[list[StatusListBillingGroupsFilterOrStr]] = Field(default=UNSET, alias="Statuses")
    """A list of billing groups to retrieve their current status for a specific time range"""

    auto_associate: Optional[bool] = Field(default=UNSET, alias="AutoAssociate")
    """Specifies if this billing group will automatically associate newly added Amazon Web Services accounts that join
    your consolidated billing family."""

    primary_account_ids: Optional[list[str]] = Field(default=UNSET, alias="PrimaryAccountIds")
    """A list of primary account IDs to filter the billing groups."""

    billing_group_types: Optional[list[BillingGroupTypeListBillingGroupsFilterOrStr]] = Field(
        default=UNSET, alias="BillingGroupTypes"
    )
    """Filter billing groups by their type."""

    names: Optional[list[BillingconductorStringSearch]] = Field(default=UNSET, alias="Names")
    """Filter billing groups by their names."""

    responsibility_transfer_arns: Optional[list[str]] = Field(default=UNSET, alias="ResponsibilityTransferArns")
    """Filter billing groups by their responsibility transfer ARNs."""


class ListBillingGroupsFilterDict(TypedDict):
    arns: NotRequired[list[str]]
    pricing_plan: NotRequired[str]
    statuses: NotRequired[list[StatusListBillingGroupsFilterOrStr]]
    auto_associate: NotRequired[bool]
    primary_account_ids: NotRequired[list[str]]
    billing_group_types: NotRequired[list[BillingGroupTypeListBillingGroupsFilterOrStr]]
    names: NotRequired[list[BillingconductorStringSearchDict]]
    responsibility_transfer_arns: NotRequired[list[str]]
