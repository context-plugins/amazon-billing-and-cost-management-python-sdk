from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListPricingRulesFilter(SdkBaseModel):
    arns: Optional[list[str]] = Field(default=UNSET, alias="Arns")
    """A list containing the pricing rule Amazon Resource Names (ARNs) to include in the API response."""


class ListPricingRulesFilterDict(TypedDict):
    arns: NotRequired[list[str]]
