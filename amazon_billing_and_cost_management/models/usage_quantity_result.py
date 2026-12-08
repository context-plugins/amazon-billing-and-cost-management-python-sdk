from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UsageQuantityResult(SdkBaseModel):
    amount: Optional[float] = UNSET
    """The numeric value of the usage quantity result."""

    unit: Optional[str] = UNSET
    """The unit of measurement for the usage quantity result."""


class UsageQuantityResultDict(TypedDict):
    amount: NotRequired[float]
    unit: NotRequired[str]
