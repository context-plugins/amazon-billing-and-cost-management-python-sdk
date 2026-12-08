from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagModel(SdkBaseModel):
    key: str = Field(alias="Key")
    """The key of the tag. Tag keys are case sensitive. Each report definition can only have up to one tag with the same
    key. If you try to add an existing tag with the same key, the existing tag value will be updated to the new
    value."""

    value: str = Field(alias="Value")
    """The value of the tag. Tag values are case-sensitive. This can be an empty string."""


class TagModelDict(TypedDict):
    key: str
    value: str
