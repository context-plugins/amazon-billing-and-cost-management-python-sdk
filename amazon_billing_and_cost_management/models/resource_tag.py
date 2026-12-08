from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ResourceTag(SdkBaseModel):
    key: str = Field(alias="Key")
    """The key that's associated with the tag."""

    value: str = Field(alias="Value")
    """The value that's associated with the tag."""


class ResourceTagDict(TypedDict):
    key: str
    value: str
