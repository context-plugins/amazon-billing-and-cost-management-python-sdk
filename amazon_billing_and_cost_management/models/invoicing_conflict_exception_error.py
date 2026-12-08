from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvoicingConflictExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    resource_id: Optional[str] = Field(default=UNSET, alias="resourceId")
    """The identifier of the resource that caused the conflict."""

    resource_type: Optional[str] = Field(default=UNSET, alias="resourceType")
    """The type of resource that caused the conflict."""


class InvoicingConflictExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    resource_id: NotRequired[str]
    resource_type: NotRequired[str]
