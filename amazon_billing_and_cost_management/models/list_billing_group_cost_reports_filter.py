from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListBillingGroupCostReportsFilter(SdkBaseModel):
    billing_group_arns: Optional[list[str]] = Field(default=UNSET, alias="BillingGroupArns")
    """The list of Amazon Resource Names (ARNs) used to filter billing groups to retrieve reports."""


class ListBillingGroupCostReportsFilterDict(TypedDict):
    billing_group_arns: NotRequired[list[str]]
