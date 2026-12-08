from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateExportResponse(SdkBaseModel):
    export_arn: Optional[str] = Field(default=UNSET, alias="ExportArn")
    """The Amazon Resource Name (ARN) for this export."""


class CreateExportResponseDict(TypedDict):
    export_arn: NotRequired[str]
