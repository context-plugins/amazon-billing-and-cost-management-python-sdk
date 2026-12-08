from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.feature_recommended_action import FeatureRecommendedActionOrStr
from .enums.severity import SeverityOrStr
from .enums.type_recommended_action import TypeRecommendedActionOrStr


class RecommendedAction(SdkBaseModel):
    id: Optional[str] = UNSET
    """The ID for the recommended action."""

    type_: Optional[TypeRecommendedActionOrStr] = Field(default=UNSET, alias="type")
    """The type of action you can take by adopting the recommended action."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The account that the recommended action is for."""

    severity: Optional[SeverityOrStr] = UNSET
    """The severity associated with the recommended action."""

    feature: Optional[FeatureRecommendedActionOrStr] = UNSET
    """The feature associated with the recommended action."""

    context: Optional[dict[str, str]] = UNSET
    """Context that applies to the recommended action."""

    next_steps: Optional[list[str]] = Field(default=UNSET, alias="nextSteps")
    """The possible next steps to execute the recommended action."""

    last_updated_time_stamp: Optional[str] = Field(default=UNSET, alias="lastUpdatedTimeStamp")
    """The time when the recommended action status was last updated."""


class RecommendedActionDict(TypedDict):
    id: NotRequired[str]
    type_: NotRequired[TypeRecommendedActionOrStr]
    account_id: NotRequired[str]
    severity: NotRequired[SeverityOrStr]
    feature: NotRequired[FeatureRecommendedActionOrStr]
    context: NotRequired[dict[str, str]]
    next_steps: NotRequired[list[str]]
    last_updated_time_stamp: NotRequired[str]
