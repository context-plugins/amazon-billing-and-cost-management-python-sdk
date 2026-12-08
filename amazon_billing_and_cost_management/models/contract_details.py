from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .private_pricing_addendum import PrivatePricingAddendum, PrivatePricingAddendumDict


class ContractDetails(SdkBaseModel):
    """Exactly one member is set."""

    private_pricing_addendum: Optional[PrivatePricingAddendum] = Field(default=UNSET, alias="privatePricingAddendum")


class ContractDetailsDict(TypedDict):
    private_pricing_addendum: NotRequired[PrivatePricingAddendumDict]
