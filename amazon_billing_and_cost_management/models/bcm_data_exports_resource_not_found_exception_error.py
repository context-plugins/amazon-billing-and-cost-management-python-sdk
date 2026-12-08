from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BcmDataExportsResourceNotFoundExceptionError(SdkBaseModel):
    message: str = Field(alias="Message")
    resource_id: str = Field(alias="ResourceId")
    """The identifier of the resource that was not found."""

    resource_type: str = Field(alias="ResourceType")
    """The type of the resource that was not found."""


class BcmDataExportsResourceNotFoundExceptionErrorDict(TypedDict):
    message: str
    resource_id: str
    resource_type: str
