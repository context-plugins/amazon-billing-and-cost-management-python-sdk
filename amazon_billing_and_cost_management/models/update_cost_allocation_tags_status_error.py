from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateCostAllocationTagsStatusError(SdkBaseModel):
    tag_key: Optional[str] = Field(default=UNSET, alias="TagKey")
    """The key for the cost allocation tag."""

    code: Optional[str] = Field(default=UNSET, alias="Code")
    """An error code representing why the action failed on this entry."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """A message explaining why the action failed on this entry."""


class UpdateCostAllocationTagsStatusErrorDict(TypedDict):
    tag_key: NotRequired[str]
    code: NotRequired[str]
    message: NotRequired[str]
