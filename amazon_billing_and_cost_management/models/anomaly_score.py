from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AnomalyScore(SdkBaseModel):
    max_score: float = Field(alias="MaxScore")
    """The maximum score that's observed during the AnomalyDateInterval."""

    current_score: float = Field(alias="CurrentScore")
    """The last observed score."""


class AnomalyScoreDict(TypedDict):
    max_score: float
    current_score: float
