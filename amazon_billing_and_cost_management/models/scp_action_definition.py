from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ScpActionDefinition(SdkBaseModel):
    policy_id: str = Field(alias="PolicyId")
    """The policy ID attached."""

    target_ids: list[str] = Field(alias="TargetIds")
    """A list of target IDs."""


class ScpActionDefinitionDict(TypedDict):
    policy_id: str
    target_ids: list[str]
