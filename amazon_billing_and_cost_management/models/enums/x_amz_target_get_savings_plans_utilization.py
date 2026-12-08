from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetSavingsPlansUtilization(str, Enum):
    AWS_INSIGHTS_INDEX_SERVICE_GET_SAVINGS_PLANS_UTILIZATION = "AWSInsightsIndexService.GetSavingsPlansUtilization"

    __str__ = str.__str__


XAmzTargetGetSavingsPlansUtilizationOrStr: TypeAlias = Annotated[
    XAmzTargetGetSavingsPlansUtilization | str, open_enum_validator(XAmzTargetGetSavingsPlansUtilization)
]
