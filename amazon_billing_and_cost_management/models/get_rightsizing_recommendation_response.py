from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rightsizing_recommendation import RightsizingRecommendation, RightsizingRecommendationDict
from .rightsizing_recommendation_configuration import (
    RightsizingRecommendationConfiguration,
    RightsizingRecommendationConfigurationDict,
)
from .rightsizing_recommendation_metadata import (
    RightsizingRecommendationMetadata,
    RightsizingRecommendationMetadataDict,
)
from .rightsizing_recommendation_summary import RightsizingRecommendationSummary, RightsizingRecommendationSummaryDict


class GetRightsizingRecommendationResponse(SdkBaseModel):
    metadata: Optional[RightsizingRecommendationMetadata] = Field(default=UNSET, alias="Metadata")
    summary: Optional[RightsizingRecommendationSummary] = Field(default=UNSET, alias="Summary")
    rightsizing_recommendations: Optional[list[RightsizingRecommendation]] = Field(
        default=UNSET, alias="RightsizingRecommendations"
    )
    """Recommendations to rightsize resources."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="NextPageToken")
    """The token to retrieve the next set of results."""

    configuration: Optional[RightsizingRecommendationConfiguration] = Field(default=UNSET, alias="Configuration")


class GetRightsizingRecommendationResponseDict(TypedDict):
    metadata: NotRequired[RightsizingRecommendationMetadataDict]
    summary: NotRequired[RightsizingRecommendationSummaryDict]
    rightsizing_recommendations: NotRequired[list[RightsizingRecommendationDict]]
    next_page_token: NotRequired[str]
    configuration: NotRequired[RightsizingRecommendationConfigurationDict]
