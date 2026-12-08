from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdatePreferences(str, Enum):
    COST_OPTIMIZATION_HUB_SERVICE_UPDATE_PREFERENCES = "CostOptimizationHubService.UpdatePreferences"

    __str__ = str.__str__


XAmzTargetUpdatePreferencesOrStr: TypeAlias = Annotated[
    XAmzTargetUpdatePreferences | str, open_enum_validator(XAmzTargetUpdatePreferences)
]
