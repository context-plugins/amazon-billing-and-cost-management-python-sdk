from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .export import Export, ExportDict
from .resource_tag import ResourceTag, ResourceTagDict


class CreateExportRequest(SdkBaseModel):
    export: Export = Field(alias="Export")
    resource_tags: Optional[list[ResourceTag]] = Field(default=UNSET, alias="ResourceTags")
    """An optional list of tags to associate with the specified export. Each tag consists of a key and a value, and each
    key must be unique for the resource."""


class CreateExportRequestDict(TypedDict):
    export: ExportDict
    resource_tags: NotRequired[list[ResourceTagDict]]
