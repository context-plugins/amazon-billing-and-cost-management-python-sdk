from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .export_reference import ExportReference, ExportReferenceDict


class ListExportsResponse(SdkBaseModel):
    exports: Optional[list[ExportReference]] = Field(default=UNSET, alias="Exports")
    """The details of the exports, including name and export status."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to retrieve the next set of results."""


class ListExportsResponseDict(TypedDict):
    exports: NotRequired[list[ExportReferenceDict]]
    next_token: NotRequired[str]
