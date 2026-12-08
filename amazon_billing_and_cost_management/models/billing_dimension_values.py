from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BillingDimensionValues(SdkBaseModel):
    key: Literal["LINKED_ACCOUNT"] = "LINKED_ACCOUNT"
    """The names of the metadata types that you can use to filter and group your results."""

    values: list[str]
    """The metadata values that you can use to filter and group your results."""


class BillingDimensionValuesDict(TypedDict):
    key: Literal["LINKED_ACCOUNT"]
    values: list[str]
