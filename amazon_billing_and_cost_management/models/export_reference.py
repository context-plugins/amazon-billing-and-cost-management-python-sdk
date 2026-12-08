from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .export_status import ExportStatus, ExportStatusDict


class ExportReference(SdkBaseModel):
    export_arn: str = Field(alias="ExportArn")
    """The Amazon Resource Name (ARN) for this export."""

    export_name: str = Field(alias="ExportName")
    """The name of this specific data export."""

    export_status: ExportStatus = Field(alias="ExportStatus")


class ExportReferenceDict(TypedDict):
    export_arn: str
    export_name: str
    export_status: ExportStatusDict
