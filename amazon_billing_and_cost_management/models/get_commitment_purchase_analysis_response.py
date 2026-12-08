from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .analysis_details import AnalysisDetails, AnalysisDetailsDict
from .commitment_purchase_analysis_configuration import (
    CommitmentPurchaseAnalysisConfiguration,
    CommitmentPurchaseAnalysisConfigurationDict,
)
from .enums.analysis_status import AnalysisStatusOrStr
from .enums.error_code_aws_cost_explorer_service_operations_api import ErrorCodeAwsCostExplorerServiceOperationsApiOrStr


class GetCommitmentPurchaseAnalysisResponse(SdkBaseModel):
    estimated_completion_time: str = Field(alias="EstimatedCompletionTime")
    """The estimated time for when the analysis will complete."""

    analysis_completion_time: Optional[str] = Field(default=UNSET, alias="AnalysisCompletionTime")
    """The completion time of the analysis."""

    analysis_started_time: str = Field(alias="AnalysisStartedTime")
    """The start time of the analysis."""

    analysis_id: str = Field(alias="AnalysisId")
    """The analysis ID that's associated with the commitment purchase analysis."""

    analysis_status: AnalysisStatusOrStr = Field(alias="AnalysisStatus")
    """The status of the analysis."""

    error_code: Optional[ErrorCodeAwsCostExplorerServiceOperationsApiOrStr] = Field(default=UNSET, alias="ErrorCode")
    """The error code used for the analysis."""

    analysis_details: Optional[AnalysisDetails] = Field(default=UNSET, alias="AnalysisDetails")
    commitment_purchase_analysis_configuration: CommitmentPurchaseAnalysisConfiguration = Field(
        alias="CommitmentPurchaseAnalysisConfiguration"
    )


class GetCommitmentPurchaseAnalysisResponseDict(TypedDict):
    estimated_completion_time: str
    analysis_completion_time: NotRequired[str]
    analysis_started_time: str
    analysis_id: str
    analysis_status: AnalysisStatusOrStr
    error_code: NotRequired[ErrorCodeAwsCostExplorerServiceOperationsApiOrStr]
    analysis_details: NotRequired[AnalysisDetailsDict]
    commitment_purchase_analysis_configuration: CommitmentPurchaseAnalysisConfigurationDict
