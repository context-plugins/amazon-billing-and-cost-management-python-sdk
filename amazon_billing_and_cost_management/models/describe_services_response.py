from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .service import Service, ServiceDict


class DescribeServicesResponse(SdkBaseModel):
    services: Optional[list[Service]] = Field(default=UNSET, alias="Services")
    """The service metadata for the service or services in the response."""

    format_version: Optional[str] = Field(default=UNSET, alias="FormatVersion")
    """The format version of the response. For example, aws_v1."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token for the next set of retrievable results."""


class DescribeServicesResponseDict(TypedDict):
    services: NotRequired[list[ServiceDict]]
    format_version: NotRequired[str]
    next_token: NotRequired[str]
