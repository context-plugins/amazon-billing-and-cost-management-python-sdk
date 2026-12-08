from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MetricValue(SdkBaseModel):
    amount: Optional[str] = Field(default=UNSET, alias="Amount")
    """The actual number that represents the metric."""

    unit: Optional[str] = Field(default=UNSET, alias="Unit")
    """The unit that the metric is given in."""


class MetricValueDict(TypedDict):
    amount: NotRequired[str]
    unit: NotRequired[str]
