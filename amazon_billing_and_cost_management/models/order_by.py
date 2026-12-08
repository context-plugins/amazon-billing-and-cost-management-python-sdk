from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.order import OrderOrStr


class OrderBy(SdkBaseModel):
    dimension: Optional[str] = UNSET
    """Sorts by dimension values."""

    order: Optional[OrderOrStr] = UNSET
    """The order that's used to sort the data."""


class OrderByDict(TypedDict):
    dimension: NotRequired[str]
    order: NotRequired[OrderOrStr]
