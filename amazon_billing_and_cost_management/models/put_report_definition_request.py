from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .report_definition import ReportDefinition, ReportDefinitionDict
from .tag_model import TagModel, TagModelDict


class PutReportDefinitionRequest(SdkBaseModel):
    report_definition: ReportDefinition = Field(alias="ReportDefinition")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags to be assigned to the report definition resource."""


class PutReportDefinitionRequestDict(TypedDict):
    report_definition: ReportDefinitionDict
    tags: NotRequired[list[TagModelDict]]
