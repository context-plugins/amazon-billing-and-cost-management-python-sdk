from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RootCauseImpact(SdkBaseModel):
    contribution: float = Field(alias="Contribution")
    """The dollar amount that this root cause contributed to the anomaly's TotalImpact."""


class RootCauseImpactDict(TypedDict):
    contribution: float
