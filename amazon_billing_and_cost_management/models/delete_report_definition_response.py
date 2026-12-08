from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteReportDefinitionResponse(SdkBaseModel):
    response_message: Optional[str] = Field(default=UNSET, alias="ResponseMessage")


class DeleteReportDefinitionResponseDict(TypedDict):
    response_message: NotRequired[str]
