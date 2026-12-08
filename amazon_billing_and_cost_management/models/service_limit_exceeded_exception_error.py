from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServiceLimitExceededExceptionError(SdkBaseModel):
    message: str = Field(alias="Message")
    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """Identifier of the resource affected."""

    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """Type of the resource affected."""

    limit_code: str = Field(alias="LimitCode")
    """The unique code identifier of the service limit that is being exceeded."""

    service_code: str = Field(alias="ServiceCode")
    """The unique code for the service of the limit that is being exceeded."""


class ServiceLimitExceededExceptionErrorDict(TypedDict):
    message: str
    resource_id: NotRequired[str]
    resource_type: NotRequired[str]
    limit_code: str
    service_code: str
