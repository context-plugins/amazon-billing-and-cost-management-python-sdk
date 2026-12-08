from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Service(SdkBaseModel):
    service_code: str = Field(alias="ServiceCode")
    """The code for the Amazon Web Services service."""

    attribute_names: Optional[list[str]] = Field(default=UNSET, alias="AttributeNames")
    """The attributes that are available for this service."""


class ServiceDict(TypedDict):
    service_code: str
    attribute_names: NotRequired[list[str]]
