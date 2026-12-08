from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dimension_values_with_attributes import DimensionValuesWithAttributes, DimensionValuesWithAttributesDict


class GetDimensionValuesResponse(SdkBaseModel):
    dimension_values: list[DimensionValuesWithAttributes] = Field(alias="DimensionValues")
    """The filters that you used to filter your request. Some dimensions are available only for a specific context. If
    you set the context to COST_AND_USAGE, you can use the following dimensions for searching: AZ - The Availability
    Zone. An example is us-east-1a. DATABASE_ENGINE - The Amazon Relational Database Service database. Examples are
    Aurora or MySQL. INSTANCE_TYPE - The type of Amazon EC2 instance. An example is m4.xlarge. LEGAL_ENTITY_NAME - The
    name of the organization that sells you Amazon Web Services services, such as Amazon Web Services. LINKED_ACCOUNT -
    The description in the attribute"""

    return_size: int = Field(alias="ReturnSize")
    """The number of results that Amazon Web Services returned at one time."""

    total_size: int = Field(alias="TotalSize")
    """The total number of search results."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="NextPageToken")
    """The token for the next set of retrievable results. Amazon Web Services provides the token when the response from
    a previous call has more results than the maximum page size."""


class GetDimensionValuesResponseDict(TypedDict):
    dimension_values: list[DimensionValuesWithAttributesDict]
    return_size: int
    total_size: int
    next_page_token: NotRequired[str]
