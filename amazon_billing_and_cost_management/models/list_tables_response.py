from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .table import Table, TableDict


class ListTablesResponse(SdkBaseModel):
    tables: Optional[list[Table]] = Field(default=UNSET, alias="Tables")
    """The list of tables."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to retrieve the next set of results."""


class ListTablesResponseDict(TypedDict):
    tables: NotRequired[list[TableDict]]
    next_token: NotRequired[str]
