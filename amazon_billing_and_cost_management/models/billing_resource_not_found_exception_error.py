from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BillingResourceNotFoundExceptionError(SdkBaseModel):
    message: str
    resource_id: str = Field(alias="resourceId")
    """Value is a list of resource IDs that were not found."""

    resource_type: str = Field(alias="resourceType")
    """Value is the type of resource that was not found."""


class BillingResourceNotFoundExceptionErrorDict(TypedDict):
    message: str
    resource_id: str
    resource_type: str
