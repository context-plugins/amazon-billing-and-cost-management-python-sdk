from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bcm_data_exports_validation_exception_field import (
    BcmDataExportsValidationExceptionField,
    BcmDataExportsValidationExceptionFieldDict,
)
from .enums.reason_aws_cost_explorer_service_export_api import ReasonAwsCostExplorerServiceExportApiOrStr


class BcmDataExportsValidationExceptionError(SdkBaseModel):
    message: str = Field(alias="Message")
    reason: Optional[ReasonAwsCostExplorerServiceExportApiOrStr] = Field(default=UNSET, alias="Reason")
    """The reason for the validation exception."""

    fields: Optional[list[BcmDataExportsValidationExceptionField]] = Field(default=UNSET, alias="Fields")
    """The list of fields that are invalid."""


class BcmDataExportsValidationExceptionErrorDict(TypedDict):
    message: str
    reason: NotRequired[ReasonAwsCostExplorerServiceExportApiOrStr]
    fields: NotRequired[list[BcmDataExportsValidationExceptionFieldDict]]
