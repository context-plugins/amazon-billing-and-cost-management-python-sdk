from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reason_aws_cost_explorer_service_operations_api import ReasonAwsCostExplorerServiceOperationsApiOrStr


class AssociateResourceError(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The reason why the resource association failed."""

    reason: Optional[ReasonAwsCostExplorerServiceOperationsApiOrStr] = Field(default=UNSET, alias="Reason")
    """A static error code that's used to classify the type of failure."""


class AssociateResourceErrorDict(TypedDict):
    message: NotRequired[str]
    reason: NotRequired[ReasonAwsCostExplorerServiceOperationsApiOrStr]
