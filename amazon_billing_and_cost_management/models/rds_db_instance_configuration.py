from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .db_instance_configuration import DbInstanceConfiguration, DbInstanceConfigurationDict


class RdsDbInstanceConfiguration(SdkBaseModel):
    instance: Optional[DbInstanceConfiguration] = UNSET


class RdsDbInstanceConfigurationDict(TypedDict):
    instance: NotRequired[DbInstanceConfigurationDict]
