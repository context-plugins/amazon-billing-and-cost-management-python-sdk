from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bcm_data_exports_validation_exception_field import (
    BcmDataExportsValidationExceptionField,
    BcmDataExportsValidationExceptionFieldDict,
)
from .enums.reason_unknown_operation import ReasonUnknownOperationOrStr


class BcmDataExportsValidationExceptionErrorAwsCostExplorerServiceOperationsApi(SdkBaseModel):
    message: str = Field(alias="Message")
    reason: Optional[ReasonUnknownOperationOrStr] = Field(default=UNSET, alias="Reason")
    """The reason for the validation exception."""

    fields: Optional[list[BcmDataExportsValidationExceptionField]] = Field(default=UNSET, alias="Fields")
    """The list of fields that are invalid."""


class BcmDataExportsValidationExceptionErrorAwsCostExplorerServiceOperationsApiDict(TypedDict):
    message: str
    reason: NotRequired[ReasonUnknownOperationOrStr]
    fields: NotRequired[list[BcmDataExportsValidationExceptionFieldDict]]
