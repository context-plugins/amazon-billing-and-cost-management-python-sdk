from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListRecommendedActions(str, Enum):
    AWS_BILLING_AND_COST_MANAGEMENT_RECOMMENDED_ACTIONS_LIST_RECOMMENDED_ACTIONS = "AWSBillingAndCostManagementRecommendedActions.ListRecommendedActions"

    __str__ = str.__str__


XAmzTargetListRecommendedActionsOrStr: TypeAlias = Annotated[
    XAmzTargetListRecommendedActions | str, open_enum_validator(XAmzTargetListRecommendedActions)
]
