from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.action_sub_type import ActionSubTypeOrStr


class SsmActionDefinition(SdkBaseModel):
    action_sub_type: ActionSubTypeOrStr = Field(alias="ActionSubType")
    """The action subType."""

    region: str = Field(alias="Region")
    """The Region to run the SSM document."""

    instance_ids: list[str] = Field(alias="InstanceIds")
    """The EC2 and RDS instance IDs."""


class SsmActionDefinitionDict(TypedDict):
    action_sub_type: ActionSubTypeOrStr
    region: str
    instance_ids: list[str]
