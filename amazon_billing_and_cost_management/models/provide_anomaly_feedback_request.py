from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.feedback_aws_cost_explorer_service_operations_api import FeedbackAwsCostExplorerServiceOperationsApiOrStr


class ProvideAnomalyFeedbackRequest(SdkBaseModel):
    anomaly_id: str = Field(alias="AnomalyId")
    """A cost anomaly ID."""

    feedback: FeedbackAwsCostExplorerServiceOperationsApiOrStr = Field(alias="Feedback")
    """Describes whether the cost anomaly was a planned activity or you considered it an anomaly."""


class ProvideAnomalyFeedbackRequestDict(TypedDict):
    anomaly_id: str
    feedback: FeedbackAwsCostExplorerServiceOperationsApiOrStr
