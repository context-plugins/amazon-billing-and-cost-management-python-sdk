from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DimensionValuesWithAttributes(SdkBaseModel):
    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The value of a dimension with a specific attribute."""

    attributes: Optional[dict[str, str]] = Field(default=UNSET, alias="Attributes")
    """The attribute that applies to a specific Dimension."""


class DimensionValuesWithAttributesDict(TypedDict):
    value: NotRequired[str]
    attributes: NotRequired[dict[str, str]]
