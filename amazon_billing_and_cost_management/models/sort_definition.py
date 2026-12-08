from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.sort_order import SortOrderOrStr


class SortDefinition(SdkBaseModel):
    key: str = Field(alias="Key")
    """The key that's used to sort the data."""

    sort_order: Optional[SortOrderOrStr] = Field(default=UNSET, alias="SortOrder")
    """The order that's used to sort the data."""


class SortDefinitionDict(TypedDict):
    key: str
    sort_order: NotRequired[SortOrderOrStr]
