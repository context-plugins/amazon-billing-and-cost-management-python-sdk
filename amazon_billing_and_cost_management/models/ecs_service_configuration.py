from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .compute_configuration import ComputeConfiguration, ComputeConfigurationDict


class EcsServiceConfiguration(SdkBaseModel):
    compute: Optional[ComputeConfiguration] = UNSET


class EcsServiceConfigurationDict(TypedDict):
    compute: NotRequired[ComputeConfigurationDict]
