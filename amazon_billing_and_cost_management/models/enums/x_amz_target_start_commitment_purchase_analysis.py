from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartCommitmentPurchaseAnalysis(str, Enum):
    AWS_INSIGHTS_INDEX_SERVICE_START_COMMITMENT_PURCHASE_ANALYSIS = "AWSInsightsIndexService.StartCommitmentPurchaseAnalysis"

    __str__ = str.__str__


XAmzTargetStartCommitmentPurchaseAnalysisOrStr: TypeAlias = Annotated[
    XAmzTargetStartCommitmentPurchaseAnalysis | str, open_enum_validator(XAmzTargetStartCommitmentPurchaseAnalysis)
]
