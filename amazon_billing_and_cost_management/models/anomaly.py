from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .anomaly_score import AnomalyScore, AnomalyScoreDict
from .enums.feedback import FeedbackOrStr
from .impact import Impact, ImpactDict
from .root_cause import RootCause, RootCauseDict


class Anomaly(SdkBaseModel):
    anomaly_id: str = Field(alias="AnomalyId")
    """The unique identifier for the anomaly."""

    anomaly_start_date: Optional[str] = Field(default=UNSET, alias="AnomalyStartDate")
    """The first day the anomaly is detected."""

    anomaly_end_date: Optional[str] = Field(default=UNSET, alias="AnomalyEndDate")
    """The last day the anomaly is detected."""

    dimension_value: Optional[str] = Field(default=UNSET, alias="DimensionValue")
    """The dimension for the anomaly (for example, an Amazon Web Services service in a service monitor)."""

    root_causes: Optional[list[RootCause]] = Field(default=UNSET, alias="RootCauses")
    """The list of identified root causes for the anomaly."""

    anomaly_score: AnomalyScore = Field(alias="AnomalyScore")
    impact: Impact = Field(alias="Impact")
    monitor_arn: str = Field(alias="MonitorArn")
    """The Amazon Resource Name (ARN) for the cost monitor that generated this anomaly."""

    feedback: Optional[FeedbackOrStr] = Field(default=UNSET, alias="Feedback")
    """The feedback value."""


class AnomalyDict(TypedDict):
    anomaly_id: str
    anomaly_start_date: NotRequired[str]
    anomaly_end_date: NotRequired[str]
    dimension_value: NotRequired[str]
    root_causes: NotRequired[list[RootCauseDict]]
    anomaly_score: AnomalyScoreDict
    impact: ImpactDict
    monitor_arn: str
    feedback: NotRequired[FeedbackOrStr]
