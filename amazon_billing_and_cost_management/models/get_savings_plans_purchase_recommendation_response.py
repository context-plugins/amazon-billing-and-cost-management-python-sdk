from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .savings_plans_purchase_recommendation import (
    SavingsPlansPurchaseRecommendation,
    SavingsPlansPurchaseRecommendationDict,
)
from .savings_plans_purchase_recommendation_metadata import (
    SavingsPlansPurchaseRecommendationMetadata,
    SavingsPlansPurchaseRecommendationMetadataDict,
)


class GetSavingsPlansPurchaseRecommendationResponse(SdkBaseModel):
    metadata: Optional[SavingsPlansPurchaseRecommendationMetadata] = Field(default=UNSET, alias="Metadata")
    savings_plans_purchase_recommendation: Optional[SavingsPlansPurchaseRecommendation] = Field(
        default=UNSET, alias="SavingsPlansPurchaseRecommendation"
    )
    next_page_token: Optional[str] = Field(default=UNSET, alias="NextPageToken")
    """The token for the next set of retrievable results. Amazon Web Services provides the token when the response from
    a previous call has more results than the maximum page size."""


class GetSavingsPlansPurchaseRecommendationResponseDict(TypedDict):
    metadata: NotRequired[SavingsPlansPurchaseRecommendationMetadataDict]
    savings_plans_purchase_recommendation: NotRequired[SavingsPlansPurchaseRecommendationDict]
    next_page_token: NotRequired[str]
