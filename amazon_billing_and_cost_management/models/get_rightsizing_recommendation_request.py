from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .expression import Expression, ExpressionDict
from .rightsizing_recommendation_configuration import (
    RightsizingRecommendationConfiguration,
    RightsizingRecommendationConfigurationDict,
)


class GetRightsizingRecommendationRequest(SdkBaseModel):
    filter: Optional[Expression] = Field(default=UNSET, alias="Filter")
    configuration: Optional[RightsizingRecommendationConfiguration] = Field(default=UNSET, alias="Configuration")
    service: str = Field(alias="Service")
    """The specific service that you want recommendations for. The only valid value for GetRightsizingRecommendation is
    "AmazonEC2"."""

    page_size: Optional[int] = Field(default=UNSET, alias="PageSize")
    """The number of recommendations that you want returned in a single response object."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="NextPageToken")
    """The pagination token that indicates the next set of results that you want to retrieve."""


class GetRightsizingRecommendationRequestDict(TypedDict):
    filter: NotRequired[ExpressionDict]
    configuration: NotRequired[RightsizingRecommendationConfigurationDict]
    service: str
    page_size: NotRequired[int]
    next_page_token: NotRequired[str]
