from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListAccountAssociationsFilter(SdkBaseModel):
    association: Optional[str] = Field(default=UNSET, alias="Association")
    """MONITORED: linked accounts that are associated to billing groups. UNMONITORED: linked accounts that are not
    associated to billing groups. Billing Group Arn: linked accounts that are associated to the provided Billing Group
    Arn."""

    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The Amazon Web Services account ID to filter on."""

    account_ids: Optional[list[str]] = Field(default=UNSET, alias="AccountIds")
    """The list of Amazon Web Services IDs to retrieve their associated billing group for a given time range."""


class ListAccountAssociationsFilterDict(TypedDict):
    association: NotRequired[str]
    account_id: NotRequired[str]
    account_ids: NotRequired[list[str]]
