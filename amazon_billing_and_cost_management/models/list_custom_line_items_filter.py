from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListCustomLineItemsFilter(SdkBaseModel):
    names: Optional[list[str]] = Field(default=UNSET, alias="Names")
    """A list of custom line items to retrieve information."""

    billing_groups: Optional[list[str]] = Field(default=UNSET, alias="BillingGroups")
    """The billing group Amazon Resource Names (ARNs) to retrieve information."""

    arns: Optional[list[str]] = Field(default=UNSET, alias="Arns")
    """A list of custom line item ARNs to retrieve information."""

    account_ids: Optional[list[str]] = Field(default=UNSET, alias="AccountIds")
    """The Amazon Web Services accounts in which this custom line item will be applied to."""


class ListCustomLineItemsFilterDict(TypedDict):
    names: NotRequired[list[str]]
    billing_groups: NotRequired[list[str]]
    arns: NotRequired[list[str]]
    account_ids: NotRequired[list[str]]
