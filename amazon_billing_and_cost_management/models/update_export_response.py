from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateExportResponse(SdkBaseModel):
    export_arn: Optional[str] = Field(default=UNSET, alias="ExportArn")
    """The Amazon Resource Name (ARN) for this export."""


class UpdateExportResponseDict(TypedDict):
    export_arn: NotRequired[str]
