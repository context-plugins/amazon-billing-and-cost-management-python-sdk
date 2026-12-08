from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AnomalyDateInterval(SdkBaseModel):
    start_date: str = Field(alias="StartDate")
    """The first date an anomaly was observed."""

    end_date: Optional[str] = Field(default=UNSET, alias="EndDate")
    """The last date an anomaly was observed."""


class AnomalyDateIntervalDict(TypedDict):
    start_date: str
    end_date: NotRequired[str]
