from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .reservation_purchase_recommendation import (
    ReservationPurchaseRecommendation,
    ReservationPurchaseRecommendationDict,
)
from .reservation_purchase_recommendation_metadata import (
    ReservationPurchaseRecommendationMetadata,
    ReservationPurchaseRecommendationMetadataDict,
)


class GetReservationPurchaseRecommendationResponse(SdkBaseModel):
    metadata: Optional[ReservationPurchaseRecommendationMetadata] = Field(default=UNSET, alias="Metadata")
    recommendations: Optional[list[ReservationPurchaseRecommendation]] = Field(default=UNSET, alias="Recommendations")
    """Recommendations for reservations to purchase."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="NextPageToken")
    """The pagination token for the next set of retrievable results."""


class GetReservationPurchaseRecommendationResponseDict(TypedDict):
    metadata: NotRequired[ReservationPurchaseRecommendationMetadataDict]
    recommendations: NotRequired[list[ReservationPurchaseRecommendationDict]]
    next_page_token: NotRequired[str]
