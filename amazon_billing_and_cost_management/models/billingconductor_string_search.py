from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BillingconductorStringSearch(SdkBaseModel):
    search_option: Literal["STARTS_WITH"] = Field(default="STARTS_WITH", alias="SearchOption")
    """The search option to be applied when performing the string search."""

    search_value: str = Field(alias="SearchValue")
    """The value to search for within the specified string field."""


class BillingconductorStringSearchDict(TypedDict):
    search_option: Literal["STARTS_WITH"]
    search_value: str
