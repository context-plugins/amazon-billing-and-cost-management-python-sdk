from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .target_instance import TargetInstance, TargetInstanceDict


class ModifyRecommendationDetail(SdkBaseModel):
    target_instances: Optional[list[TargetInstance]] = Field(default=UNSET, alias="TargetInstances")
    """Determines whether this instance type is the Amazon Web Services default recommendation."""


class ModifyRecommendationDetailDict(TypedDict):
    target_instances: NotRequired[list[TargetInstanceDict]]
