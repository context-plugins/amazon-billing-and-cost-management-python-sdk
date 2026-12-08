from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ContractAccount(SdkBaseModel):
    account_id: str = Field(alias="accountId")
    """The account ID."""

    is_gdn: bool = Field(alias="isGdn")
    """When true, Support charges are calculated on charges before private discounts. When false, they are calculated
    after private discounts."""


class ContractAccountDict(TypedDict):
    account_id: str
    is_gdn: bool
