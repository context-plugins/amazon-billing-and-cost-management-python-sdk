from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Attribute(SdkBaseModel):
    key: Optional[str] = Field(default=UNSET, alias="Key")
    """The key in a key-value pair that describes the margin summary."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The value in a key-value pair that describes the margin summary."""


class AttributeDict(TypedDict):
    key: NotRequired[str]
    value: NotRequired[str]
