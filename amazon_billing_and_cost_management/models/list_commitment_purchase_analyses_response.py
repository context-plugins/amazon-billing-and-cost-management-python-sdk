from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .analysis_summary import AnalysisSummary, AnalysisSummaryDict


class ListCommitmentPurchaseAnalysesResponse(SdkBaseModel):
    analysis_summary_list: Optional[list[AnalysisSummary]] = Field(default=UNSET, alias="AnalysisSummaryList")
    """The list of analyses."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="NextPageToken")
    """The token to retrieve the next set of results."""


class ListCommitmentPurchaseAnalysesResponseDict(TypedDict):
    analysis_summary_list: NotRequired[list[AnalysisSummaryDict]]
    next_page_token: NotRequired[str]
