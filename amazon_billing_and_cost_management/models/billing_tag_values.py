from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BillingTagValues(SdkBaseModel):
    key: str
    """The key for the tag."""

    values: list[str]
    """The specific value of the tag."""


class BillingTagValuesDict(TypedDict):
    key: str
    values: list[str]
