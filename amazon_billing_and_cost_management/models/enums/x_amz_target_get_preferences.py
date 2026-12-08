from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetPreferences(str, Enum):
    COST_OPTIMIZATION_HUB_SERVICE_GET_PREFERENCES = "CostOptimizationHubService.GetPreferences"

    __str__ = str.__str__


XAmzTargetGetPreferencesOrStr: TypeAlias = Annotated[
    XAmzTargetGetPreferences | str, open_enum_validator(XAmzTargetGetPreferences)
]
