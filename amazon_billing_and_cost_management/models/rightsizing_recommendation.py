from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .current_instance import CurrentInstance, CurrentInstanceDict
from .enums.finding_reason_code import FindingReasonCodeOrStr
from .enums.rightsizing_type import RightsizingTypeOrStr
from .modify_recommendation_detail import ModifyRecommendationDetail, ModifyRecommendationDetailDict
from .terminate_recommendation_detail import TerminateRecommendationDetail, TerminateRecommendationDetailDict


class RightsizingRecommendation(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The account that this recommendation is for."""

    current_instance: Optional[CurrentInstance] = Field(default=UNSET, alias="CurrentInstance")
    rightsizing_type: Optional[RightsizingTypeOrStr] = Field(default=UNSET, alias="RightsizingType")
    """A recommendation to either terminate or modify the resource."""

    modify_recommendation_detail: Optional[ModifyRecommendationDetail] = Field(
        default=UNSET, alias="ModifyRecommendationDetail"
    )
    terminate_recommendation_detail: Optional[TerminateRecommendationDetail] = Field(
        default=UNSET, alias="TerminateRecommendationDetail"
    )
    finding_reason_codes: Optional[list[FindingReasonCodeOrStr]] = Field(default=UNSET, alias="FindingReasonCodes")
    """The list of possible reasons why the recommendation is generated, such as under- or over-utilization of specific
    metrics (for example, CPU, Memory, Network)."""


class RightsizingRecommendationDict(TypedDict):
    account_id: NotRequired[str]
    current_instance: NotRequired[CurrentInstanceDict]
    rightsizing_type: NotRequired[RightsizingTypeOrStr]
    modify_recommendation_detail: NotRequired[ModifyRecommendationDetailDict]
    terminate_recommendation_detail: NotRequired[TerminateRecommendationDetailDict]
    finding_reason_codes: NotRequired[list[FindingReasonCodeOrStr]]
