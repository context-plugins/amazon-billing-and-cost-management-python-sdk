from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetCommitmentPurchaseAnalysisRequest(SdkBaseModel):
    analysis_id: str = Field(alias="AnalysisId")
    """The analysis ID that's associated with the commitment purchase analysis."""


class GetCommitmentPurchaseAnalysisRequestDict(TypedDict):
    analysis_id: str
