from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .recommendation_detail_data import RecommendationDetailData, RecommendationDetailDataDict


class GetSavingsPlanPurchaseRecommendationDetailsResponse(SdkBaseModel):
    recommendation_detail_id: Optional[str] = Field(default=UNSET, alias="RecommendationDetailId")
    """The ID that is associated with the Savings Plan recommendation."""

    recommendation_detail_data: Optional[RecommendationDetailData] = Field(
        default=UNSET, alias="RecommendationDetailData"
    )


class GetSavingsPlanPurchaseRecommendationDetailsResponseDict(TypedDict):
    recommendation_detail_id: NotRequired[str]
    recommendation_detail_data: NotRequired[RecommendationDetailDataDict]
