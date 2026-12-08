from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .business_support_subscription_contract import (
    BusinessSupportSubscriptionContract,
    BusinessSupportSubscriptionContractDict,
)


class ListBusinessSupportSubscriptionHistoryResponse(SdkBaseModel):
    subscription_contracts: list[BusinessSupportSubscriptionContract] = Field(alias="subscriptionContracts")
    """The list of Business Support subscription contracts."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token for the next page of results."""


class ListBusinessSupportSubscriptionHistoryResponseDict(TypedDict):
    subscription_contracts: list[BusinessSupportSubscriptionContractDict]
    next_token: NotRequired[str]
