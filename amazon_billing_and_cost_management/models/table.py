from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .table_property_description import TablePropertyDescription, TablePropertyDescriptionDict


class Table(SdkBaseModel):
    table_name: Optional[str] = Field(default=UNSET, alias="TableName")
    """The name of the table."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description for the table."""

    table_properties: Optional[list[TablePropertyDescription]] = Field(default=UNSET, alias="TableProperties")
    """The properties for the table."""


class TableDict(TypedDict):
    table_name: NotRequired[str]
    description: NotRequired[str]
    table_properties: NotRequired[list[TablePropertyDescriptionDict]]
