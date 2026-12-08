from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .export import Export, ExportDict


class UpdateExportRequest(SdkBaseModel):
    export_arn: str = Field(alias="ExportArn")
    """The Amazon Resource Name (ARN) for this export."""

    export: Export = Field(alias="Export")


class UpdateExportRequestDict(TypedDict):
    export_arn: str
    export: ExportDict
