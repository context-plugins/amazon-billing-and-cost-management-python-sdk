from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.action_threshold_type import ActionThresholdTypeOrStr


class ActionThreshold(SdkBaseModel):
    action_threshold_value: float = Field(alias="ActionThresholdValue")
    action_threshold_type: ActionThresholdTypeOrStr = Field(alias="ActionThresholdType")


class ActionThresholdDict(TypedDict):
    action_threshold_value: float
    action_threshold_type: ActionThresholdTypeOrStr
