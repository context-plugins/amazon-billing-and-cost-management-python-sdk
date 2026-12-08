from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .savings_plans_purchase_analysis_configuration import (
    SavingsPlansPurchaseAnalysisConfiguration,
    SavingsPlansPurchaseAnalysisConfigurationDict,
)


class CommitmentPurchaseAnalysisConfiguration(SdkBaseModel):
    savings_plans_purchase_analysis_configuration: Optional[SavingsPlansPurchaseAnalysisConfiguration] = Field(
        default=UNSET, alias="SavingsPlansPurchaseAnalysisConfiguration"
    )


class CommitmentPurchaseAnalysisConfigurationDict(TypedDict):
    savings_plans_purchase_analysis_configuration: NotRequired[SavingsPlansPurchaseAnalysisConfigurationDict]
