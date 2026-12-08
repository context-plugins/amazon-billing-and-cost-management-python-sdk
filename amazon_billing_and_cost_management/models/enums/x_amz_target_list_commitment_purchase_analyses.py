from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListCommitmentPurchaseAnalyses(str, Enum):
    AWS_INSIGHTS_INDEX_SERVICE_LIST_COMMITMENT_PURCHASE_ANALYSES = "AWSInsightsIndexService.ListCommitmentPurchaseAnalyses"

    __str__ = str.__str__


XAmzTargetListCommitmentPurchaseAnalysesOrStr: TypeAlias = Annotated[
    XAmzTargetListCommitmentPurchaseAnalyses | str, open_enum_validator(XAmzTargetListCommitmentPurchaseAnalyses)
]
