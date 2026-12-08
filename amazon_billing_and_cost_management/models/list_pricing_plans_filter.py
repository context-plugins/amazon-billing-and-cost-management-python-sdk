from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListPricingPlansFilter(SdkBaseModel):
    arns: Optional[list[str]] = Field(default=UNSET, alias="Arns")
    """A list of pricing plan Amazon Resource Names (ARNs) to retrieve information."""


class ListPricingPlansFilterDict(TypedDict):
    arns: NotRequired[list[str]]
