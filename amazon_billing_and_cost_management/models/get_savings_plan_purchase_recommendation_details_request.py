from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetSavingsPlanPurchaseRecommendationDetailsRequest(SdkBaseModel):
    recommendation_detail_id: str = Field(alias="RecommendationDetailId")
    """The ID that is associated with the Savings Plan recommendation."""


class GetSavingsPlanPurchaseRecommendationDetailsRequestDict(TypedDict):
    recommendation_detail_id: str
