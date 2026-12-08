from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .reservation_aggregates import ReservationAggregates, ReservationAggregatesDict


class ReservationUtilizationGroup(SdkBaseModel):
    key: Optional[str] = Field(default=UNSET, alias="Key")
    """The key for a specific reservation attribute."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The value of a specific reservation attribute."""

    attributes: Optional[dict[str, str]] = Field(default=UNSET, alias="Attributes")
    """The attributes for this group of reservations."""

    utilization: Optional[ReservationAggregates] = Field(default=UNSET, alias="Utilization")


class ReservationUtilizationGroupDict(TypedDict):
    key: NotRequired[str]
    value: NotRequired[str]
    attributes: NotRequired[dict[str, str]]
    utilization: NotRequired[ReservationAggregatesDict]
