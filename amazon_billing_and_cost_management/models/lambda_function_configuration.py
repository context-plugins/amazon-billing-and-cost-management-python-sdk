from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .compute_configuration import ComputeConfiguration, ComputeConfigurationDict


class LambdaFunctionConfiguration(SdkBaseModel):
    compute: Optional[ComputeConfiguration] = UNSET


class LambdaFunctionConfigurationDict(TypedDict):
    compute: NotRequired[ComputeConfigurationDict]
