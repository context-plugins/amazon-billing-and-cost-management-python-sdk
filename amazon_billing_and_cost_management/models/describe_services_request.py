from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeServicesRequest(SdkBaseModel):
    service_code: Optional[str] = Field(default=UNSET, alias="ServiceCode")
    """The code for the service whose information you want to retrieve, such as AmazonEC2. You can use the ServiceCode
    to filter the results in a GetProducts call. To retrieve a list of all services, leave this blank."""

    format_version: Optional[str] = Field(default=UNSET, alias="FormatVersion")
    """The format version that you want the response to be in. Valid values are: aws_v1"""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token that indicates the next set of results that you want to retrieve."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results that you want returned in the response."""


class DescribeServicesRequestDict(TypedDict):
    service_code: NotRequired[str]
    format_version: NotRequired[str]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
