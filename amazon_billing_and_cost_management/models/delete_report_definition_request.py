from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteReportDefinitionRequest(SdkBaseModel):
    report_name: str = Field(alias="ReportName")
    """The name of the report that you want to delete. The name must be unique, is case sensitive, and can't include
    spaces."""


class DeleteReportDefinitionRequestDict(TypedDict):
    report_name: str
