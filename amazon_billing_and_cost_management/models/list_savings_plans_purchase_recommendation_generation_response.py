from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .generation_summary import GenerationSummary, GenerationSummaryDict


class ListSavingsPlansPurchaseRecommendationGenerationResponse(SdkBaseModel):
    generation_summary_list: Optional[list[GenerationSummary]] = Field(default=UNSET, alias="GenerationSummaryList")
    """The list of historical recommendation generations."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="NextPageToken")
    """The token to retrieve the next set of results."""


class ListSavingsPlansPurchaseRecommendationGenerationResponseDict(TypedDict):
    generation_summary_list: NotRequired[list[GenerationSummaryDict]]
    next_page_token: NotRequired[str]
