from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StartCommitmentPurchaseAnalysisResponse(SdkBaseModel):
    analysis_id: str = Field(alias="AnalysisId")
    """The analysis ID that's associated with the commitment purchase analysis."""

    analysis_started_time: str = Field(alias="AnalysisStartedTime")
    """The start time of the analysis."""

    estimated_completion_time: str = Field(alias="EstimatedCompletionTime")
    """The estimated time for when the analysis will complete."""


class StartCommitmentPurchaseAnalysisResponseDict(TypedDict):
    analysis_id: str
    analysis_started_time: str
    estimated_completion_time: str
