from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.analysis_status import AnalysisStatusOrStr


class ListCommitmentPurchaseAnalysesRequest(SdkBaseModel):
    analysis_status: Optional[AnalysisStatusOrStr] = Field(default=UNSET, alias="AnalysisStatus")
    """The status of the analysis."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="NextPageToken")
    """The token to retrieve the next set of results."""

    page_size: Optional[int] = Field(default=UNSET, alias="PageSize")
    """The number of analyses that you want returned in a single response object."""

    analysis_ids: Optional[list[str]] = Field(default=UNSET, alias="AnalysisIds")
    """The analysis IDs associated with the commitment purchase analyses."""


class ListCommitmentPurchaseAnalysesRequestDict(TypedDict):
    analysis_status: NotRequired[AnalysisStatusOrStr]
    next_page_token: NotRequired[str]
    page_size: NotRequired[int]
    analysis_ids: NotRequired[list[str]]
