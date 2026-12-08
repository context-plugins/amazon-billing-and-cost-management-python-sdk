from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BcmDashboardsResourceTag(SdkBaseModel):
    key: str
    """The key of the tag to be attached to the dashboard resource."""

    value: str
    """The value of the tag to be attached to the dashboard resource."""


class BcmDashboardsResourceTagDict(TypedDict):
    key: str
    value: str
