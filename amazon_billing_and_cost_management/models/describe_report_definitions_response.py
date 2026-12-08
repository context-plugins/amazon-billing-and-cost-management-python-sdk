from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .report_definition import ReportDefinition, ReportDefinitionDict


class DescribeReportDefinitionsResponse(SdkBaseModel):
    report_definitions: Optional[list[ReportDefinition]] = Field(default=UNSET, alias="ReportDefinitions")
    """An Amazon Web Services Cost and Usage Report list owned by the account."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")


class DescribeReportDefinitionsResponseDict(TypedDict):
    report_definitions: NotRequired[list[ReportDefinitionDict]]
    next_token: NotRequired[str]
