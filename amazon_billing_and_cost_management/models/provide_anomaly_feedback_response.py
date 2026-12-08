from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ProvideAnomalyFeedbackResponse(SdkBaseModel):
    anomaly_id: str = Field(alias="AnomalyId")
    """The ID of the modified cost anomaly."""


class ProvideAnomalyFeedbackResponseDict(TypedDict):
    anomaly_id: str
