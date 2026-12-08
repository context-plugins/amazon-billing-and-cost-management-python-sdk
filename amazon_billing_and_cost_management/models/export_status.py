from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_code_aws_cost_explorer_service_export_api import StatusCodeAwsCostExplorerServiceExportApiOrStr
from .enums.status_reason_aws_cost_explorer_service_export_api import StatusReasonAwsCostExplorerServiceExportApiOrStr


class ExportStatus(SdkBaseModel):
    status_code: Optional[StatusCodeAwsCostExplorerServiceExportApiOrStr] = Field(default=UNSET, alias="StatusCode")
    """The status code for the request."""

    status_reason: Optional[StatusReasonAwsCostExplorerServiceExportApiOrStr] = Field(
        default=UNSET, alias="StatusReason"
    )
    """The description for the status code."""

    created_at: Optional[str] = Field(default=UNSET, alias="CreatedAt")
    """The timestamp of when the export was created."""

    last_updated_at: Optional[str] = Field(default=UNSET, alias="LastUpdatedAt")
    """The timestamp of when the export was updated."""

    last_refreshed_at: Optional[str] = Field(default=UNSET, alias="LastRefreshedAt")
    """The timestamp of when the export was last generated."""


class ExportStatusDict(TypedDict):
    status_code: NotRequired[StatusCodeAwsCostExplorerServiceExportApiOrStr]
    status_reason: NotRequired[StatusReasonAwsCostExplorerServiceExportApiOrStr]
    created_at: NotRequired[str]
    last_updated_at: NotRequired[str]
    last_refreshed_at: NotRequired[str]
