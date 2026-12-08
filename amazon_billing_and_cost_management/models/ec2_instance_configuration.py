from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_configuration import InstanceConfiguration, InstanceConfigurationDict


class Ec2InstanceConfiguration(SdkBaseModel):
    instance: Optional[InstanceConfiguration] = UNSET


class Ec2InstanceConfigurationDict(TypedDict):
    instance: NotRequired[InstanceConfigurationDict]
