from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BillingCostCategoryValues(SdkBaseModel):
    key: str
    """The unique name of the Cost Category."""

    values: list[str]
    """The specific value of the Cost Category."""


class BillingCostCategoryValuesDict(TypedDict):
    key: str
    values: list[str]
