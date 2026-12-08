from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvoicingAccessDeniedExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    resource_name: Optional[str] = Field(default=UNSET, alias="resourceName")
    """You don't have sufficient access to perform this action."""


class InvoicingAccessDeniedExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    resource_name: NotRequired[str]
