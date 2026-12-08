from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetSavingsPlansCoverage(str, Enum):
    AWS_INSIGHTS_INDEX_SERVICE_GET_SAVINGS_PLANS_COVERAGE = "AWSInsightsIndexService.GetSavingsPlansCoverage"

    __str__ = str.__str__


XAmzTargetGetSavingsPlansCoverageOrStr: TypeAlias = Annotated[
    XAmzTargetGetSavingsPlansCoverage | str, open_enum_validator(XAmzTargetGetSavingsPlansCoverage)
]
