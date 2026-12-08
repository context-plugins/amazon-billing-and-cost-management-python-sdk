from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetSavingsPlansUtilizationDetails(str, Enum):
    AWS_INSIGHTS_INDEX_SERVICE_GET_SAVINGS_PLANS_UTILIZATION_DETAILS = "AWSInsightsIndexService.GetSavingsPlansUtilizationDetails"

    __str__ = str.__str__


XAmzTargetGetSavingsPlansUtilizationDetailsOrStr: TypeAlias = Annotated[
    XAmzTargetGetSavingsPlansUtilizationDetails | str, open_enum_validator(XAmzTargetGetSavingsPlansUtilizationDetails)
]
