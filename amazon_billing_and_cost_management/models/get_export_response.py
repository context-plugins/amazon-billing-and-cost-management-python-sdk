from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .export import Export, ExportDict
from .export_status import ExportStatus, ExportStatusDict


class GetExportResponse(SdkBaseModel):
    export: Optional[Export] = Field(default=UNSET, alias="Export")
    export_status: Optional[ExportStatus] = Field(default=UNSET, alias="ExportStatus")


class GetExportResponseDict(TypedDict):
    export: NotRequired[ExportDict]
    export_status: NotRequired[ExportStatusDict]
