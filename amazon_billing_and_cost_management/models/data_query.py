from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataQuery(SdkBaseModel):
    query_statement: str = Field(alias="QueryStatement")
    """The query statement."""

    table_configurations: Optional[dict[str, str]] = Field(default=UNSET, alias="TableConfigurations")
    """The table configuration."""


class DataQueryDict(TypedDict):
    query_statement: str
    table_configurations: NotRequired[dict[str, str]]
