from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .commitment_purchase_analysis_configuration import (
    CommitmentPurchaseAnalysisConfiguration,
    CommitmentPurchaseAnalysisConfigurationDict,
)


class StartCommitmentPurchaseAnalysisRequest(SdkBaseModel):
    commitment_purchase_analysis_configuration: CommitmentPurchaseAnalysisConfiguration = Field(
        alias="CommitmentPurchaseAnalysisConfiguration"
    )


class StartCommitmentPurchaseAnalysisRequestDict(TypedDict):
    commitment_purchase_analysis_configuration: CommitmentPurchaseAnalysisConfigurationDict
