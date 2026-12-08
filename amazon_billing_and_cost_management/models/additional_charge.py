from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AdditionalCharge(SdkBaseModel):
    description: str
    """A description of the additional charge."""

    amount: Optional[str] = UNSET
    """The charge amount."""

    charge_type: Optional[str] = Field(default=UNSET, alias="chargeType")
    """The type of additional charge."""


class AdditionalChargeDict(TypedDict):
    description: str
    amount: NotRequired[str]
    charge_type: NotRequired[str]
