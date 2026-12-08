from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_value import AttributeValue, AttributeValueDict


class GetAttributeValuesResponse(SdkBaseModel):
    attribute_values: Optional[list[AttributeValue]] = Field(default=UNSET, alias="AttributeValues")
    """The list of values for an attribute. For example, Throughput Optimized HDD and Provisioned IOPS are two available
    values for the AmazonEC2 volumeType."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token that indicates the next set of results to retrieve."""


class GetAttributeValuesResponseDict(TypedDict):
    attribute_values: NotRequired[list[AttributeValueDict]]
    next_token: NotRequired[str]
