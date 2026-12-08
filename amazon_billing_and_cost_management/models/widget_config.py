from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .display_config import DisplayConfig, DisplayConfigDict
from .query_parameters import QueryParameters, QueryParametersDict


class WidgetConfig(SdkBaseModel):
    query_parameters: QueryParameters = Field(alias="queryParameters")
    """Exactly one member is set."""

    display_config: DisplayConfig = Field(alias="displayConfig")
    """Exactly one member is set."""


class WidgetConfigDict(TypedDict):
    query_parameters: QueryParametersDict
    display_config: DisplayConfigDict
