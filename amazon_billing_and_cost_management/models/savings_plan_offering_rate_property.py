from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SavingsPlanOfferingRateProperty(SdkBaseModel):
    name: Optional[str] = UNSET
    """The property name."""

    value: Optional[str] = UNSET
    """The property value."""


class SavingsPlanOfferingRatePropertyDict(TypedDict):
    name: NotRequired[str]
    value: NotRequired[str]
