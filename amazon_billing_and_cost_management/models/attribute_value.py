from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AttributeValue(SdkBaseModel):
    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The specific value of an attributeName."""


class AttributeValueDict(TypedDict):
    value: NotRequired[str]
