from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Spend(SdkBaseModel):
    amount: str = Field(alias="Amount")
    """The cost or usage amount that's associated with a budget forecast, actual spend, or budget threshold."""

    unit: str = Field(alias="Unit")
    """The unit of measurement that's used for the budget forecast, actual spend, or budget threshold."""


class SpendDict(TypedDict):
    amount: str
    unit: str
