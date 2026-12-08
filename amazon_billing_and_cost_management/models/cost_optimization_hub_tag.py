from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CostOptimizationHubTag(SdkBaseModel):
    key: Optional[str] = UNSET
    """The key that's associated with the tag."""

    value: Optional[str] = UNSET
    """The value that's associated with the tag."""


class CostOptimizationHubTagDict(TypedDict):
    key: NotRequired[str]
    value: NotRequired[str]
