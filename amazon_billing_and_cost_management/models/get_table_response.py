from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .column import Column, ColumnDict


class GetTableResponse(SdkBaseModel):
    table_name: Optional[str] = Field(default=UNSET, alias="TableName")
    """The name of the table."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The table description."""

    table_properties: Optional[dict[str, str]] = Field(default=UNSET, alias="TableProperties")
    """TableProperties are additional configurations you can provide to change the data and schema of a table. Each
    table can have different TableProperties. Tables are not required to have any TableProperties. Each table property
    has a default value that it assumes if not specified."""

    schema_value: Optional[list[Column]] = Field(default=UNSET, alias="Schema")
    """The schema of the table."""


class GetTableResponseDict(TypedDict):
    table_name: NotRequired[str]
    description: NotRequired[str]
    table_properties: NotRequired[dict[str, str]]
    schema_value: NotRequired[list[ColumnDict]]
