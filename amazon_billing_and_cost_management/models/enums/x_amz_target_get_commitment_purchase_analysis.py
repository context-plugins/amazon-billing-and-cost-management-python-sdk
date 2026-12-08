from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetCommitmentPurchaseAnalysis(str, Enum):
    AWS_INSIGHTS_INDEX_SERVICE_GET_COMMITMENT_PURCHASE_ANALYSIS = "AWSInsightsIndexService.GetCommitmentPurchaseAnalysis"

    __str__ = str.__str__


XAmzTargetGetCommitmentPurchaseAnalysisOrStr: TypeAlias = Annotated[
    XAmzTargetGetCommitmentPurchaseAnalysis | str, open_enum_validator(XAmzTargetGetCommitmentPurchaseAnalysis)
]
