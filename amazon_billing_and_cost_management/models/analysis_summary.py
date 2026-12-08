from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .commitment_purchase_analysis_configuration import (
    CommitmentPurchaseAnalysisConfiguration,
    CommitmentPurchaseAnalysisConfigurationDict,
)
from .enums.analysis_status import AnalysisStatusOrStr
from .enums.error_code_aws_cost_explorer_service_operations_api import ErrorCodeAwsCostExplorerServiceOperationsApiOrStr


class AnalysisSummary(SdkBaseModel):
    estimated_completion_time: Optional[str] = Field(default=UNSET, alias="EstimatedCompletionTime")
    """The estimated time for when the analysis will complete."""

    analysis_completion_time: Optional[str] = Field(default=UNSET, alias="AnalysisCompletionTime")
    """The completion time of the analysis."""

    analysis_started_time: Optional[str] = Field(default=UNSET, alias="AnalysisStartedTime")
    """The start time of the analysis."""

    analysis_status: Optional[AnalysisStatusOrStr] = Field(default=UNSET, alias="AnalysisStatus")
    """The status of the analysis."""

    error_code: Optional[ErrorCodeAwsCostExplorerServiceOperationsApiOrStr] = Field(default=UNSET, alias="ErrorCode")
    """The error code used for the analysis."""

    analysis_id: Optional[str] = Field(default=UNSET, alias="AnalysisId")
    """The analysis ID that's associated with the commitment purchase analysis."""

    commitment_purchase_analysis_configuration: Optional[CommitmentPurchaseAnalysisConfiguration] = Field(
        default=UNSET, alias="CommitmentPurchaseAnalysisConfiguration"
    )


class AnalysisSummaryDict(TypedDict):
    estimated_completion_time: NotRequired[str]
    analysis_completion_time: NotRequired[str]
    analysis_started_time: NotRequired[str]
    analysis_status: NotRequired[AnalysisStatusOrStr]
    error_code: NotRequired[ErrorCodeAwsCostExplorerServiceOperationsApiOrStr]
    analysis_id: NotRequired[str]
    commitment_purchase_analysis_configuration: NotRequired[CommitmentPurchaseAnalysisConfigurationDict]
