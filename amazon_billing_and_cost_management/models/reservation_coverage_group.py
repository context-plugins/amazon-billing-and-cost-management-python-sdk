from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .coverage import Coverage, CoverageDict


class ReservationCoverageGroup(SdkBaseModel):
    attributes: Optional[dict[str, str]] = Field(default=UNSET, alias="Attributes")
    """The attributes for this group of reservations."""

    coverage: Optional[Coverage] = Field(default=UNSET, alias="Coverage")


class ReservationCoverageGroupDict(TypedDict):
    attributes: NotRequired[dict[str, str]]
    coverage: NotRequired[CoverageDict]
