from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetExportRequest(SdkBaseModel):
    export_arn: str = Field(alias="ExportArn")
    """The Amazon Resource Name (ARN) for this export."""


class GetExportRequestDict(TypedDict):
    export_arn: str
