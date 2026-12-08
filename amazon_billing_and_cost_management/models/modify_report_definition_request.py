from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .report_definition import ReportDefinition, ReportDefinitionDict


class ModifyReportDefinitionRequest(SdkBaseModel):
    report_name: str = Field(alias="ReportName")
    report_definition: ReportDefinition = Field(alias="ReportDefinition")


class ModifyReportDefinitionRequestDict(TypedDict):
    report_name: str
    report_definition: ReportDefinitionDict
