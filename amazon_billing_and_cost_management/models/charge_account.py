from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ChargeAccount(SdkBaseModel):
    account_id: str = Field(alias="accountId")
    """The account ID."""

    charge_percentage: str = Field(alias="chargePercentage")
    """The percentage of the total Support charge allocated to this account. This is 0.0 when supportAllocationMethod =
    Proportional."""


class ChargeAccountDict(TypedDict):
    account_id: str
    charge_percentage: str
