from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metric_value import MetricValue, MetricValueDict


class Group(SdkBaseModel):
    keys: Optional[list[str]] = Field(default=UNSET, alias="Keys")
    """The keys that are included in this group."""

    metrics: Optional[dict[str, MetricValue]] = Field(default=UNSET, alias="Metrics")
    """The metrics that are included in this group."""


class GroupDict(TypedDict):
    keys: NotRequired[list[str]]
    metrics: NotRequired[dict[str, MetricValueDict]]
