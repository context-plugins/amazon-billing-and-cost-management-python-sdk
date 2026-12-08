from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.generation_status_list_savings_plans_purchase_recommendation_generation_request import (
    GenerationStatusListSavingsPlansPurchaseRecommendationGenerationRequestOrStr,
)


class ListSavingsPlansPurchaseRecommendationGenerationRequest(SdkBaseModel):
    generation_status: Optional[GenerationStatusListSavingsPlansPurchaseRecommendationGenerationRequestOrStr] = Field(
        default=UNSET, alias="GenerationStatus"
    )
    """The status of the recommendation generation."""

    recommendation_ids: Optional[list[str]] = Field(default=UNSET, alias="RecommendationIds")
    """The IDs for each specific recommendation."""

    page_size: Optional[int] = Field(default=UNSET, alias="PageSize")
    """The number of recommendations that you want returned in a single response object."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="NextPageToken")
    """The token to retrieve the next set of results."""


class ListSavingsPlansPurchaseRecommendationGenerationRequestDict(TypedDict):
    generation_status: NotRequired[GenerationStatusListSavingsPlansPurchaseRecommendationGenerationRequestOrStr]
    recommendation_ids: NotRequired[list[str]]
    page_size: NotRequired[int]
    next_page_token: NotRequired[str]
