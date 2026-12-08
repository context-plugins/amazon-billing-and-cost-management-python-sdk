from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetTableRequest(SdkBaseModel):
    table_name: str = Field(alias="TableName")
    """The name of the table."""

    table_properties: Optional[dict[str, str]] = Field(default=UNSET, alias="TableProperties")
    """TableProperties are additional configurations you can provide to change the data and schema of a table. Each
    table can have different TableProperties. Tables are not required to have any TableProperties. Each table property
    has a default value that it assumes if not specified."""


class GetTableRequestDict(TypedDict):
    table_name: str
    table_properties: NotRequired[dict[str, str]]
