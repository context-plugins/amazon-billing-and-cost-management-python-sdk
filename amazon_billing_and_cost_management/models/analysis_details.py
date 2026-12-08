from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .savings_plans_purchase_analysis_details import (
    SavingsPlansPurchaseAnalysisDetails,
    SavingsPlansPurchaseAnalysisDetailsDict,
)


class AnalysisDetails(SdkBaseModel):
    savings_plans_purchase_analysis_details: Optional[SavingsPlansPurchaseAnalysisDetails] = Field(
        default=UNSET, alias="SavingsPlansPurchaseAnalysisDetails"
    )


class AnalysisDetailsDict(TypedDict):
    savings_plans_purchase_analysis_details: NotRequired[SavingsPlansPurchaseAnalysisDetailsDict]
