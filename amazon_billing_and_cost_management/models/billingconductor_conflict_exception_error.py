from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reason_resourcenameconflict import ReasonResourcenameconflictOrStr


class BillingconductorConflictExceptionError(SdkBaseModel):
    message: str = Field(alias="Message")
    resource_id: str = Field(alias="ResourceId")
    """Identifier of the resource in use."""

    resource_type: str = Field(alias="ResourceType")
    """Type of the resource in use."""

    reason: Optional[ReasonResourcenameconflictOrStr] = Field(default=UNSET, alias="Reason")
    """Reason for the inconsistent state."""


class BillingconductorConflictExceptionErrorDict(TypedDict):
    message: str
    resource_id: str
    resource_type: str
    reason: NotRequired[ReasonResourcenameconflictOrStr]
