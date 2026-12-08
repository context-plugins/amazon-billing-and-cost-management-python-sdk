from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BusinessSupportServiceSpend(SdkBaseModel):
    contributing_service: str = Field(alias="contributingService")
    """The name of the Amazon Web Services service contributing to the Support-eligible spend."""

    item_type: str = Field(alias="itemType")
    """The type of the line item. Valid values: Usage."""

    description: Optional[str] = UNSET
    """A human-readable description of the service spend entry."""

    charge_amount: str = Field(alias="chargeAmount")
    """The Support-eligible spend amount for this service."""

    currency: str
    """The ISO 4217 currency code for the charge amount (for example, USD)."""


class BusinessSupportServiceSpendDict(TypedDict):
    contributing_service: str
    item_type: str
    description: NotRequired[str]
    charge_amount: str
    currency: str
