from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Column(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The column name."""

    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """The kind of data a column stores."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description for a column."""


class ColumnDict(TypedDict):
    name: NotRequired[str]
    type_: NotRequired[str]
    description: NotRequired[str]
