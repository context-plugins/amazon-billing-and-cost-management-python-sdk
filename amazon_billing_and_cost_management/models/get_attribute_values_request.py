from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetAttributeValuesRequest(SdkBaseModel):
    service_code: str = Field(alias="ServiceCode")
    """The service code for the service whose attributes you want to retrieve. For example, if you want the retrieve an
    EC2 attribute, use AmazonEC2."""

    attribute_name: str = Field(alias="AttributeName")
    """The name of the attribute that you want to retrieve the values for, such as volumeType."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token that indicates the next set of results that you want to retrieve."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return in response."""


class GetAttributeValuesRequestDict(TypedDict):
    service_code: str
    attribute_name: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
