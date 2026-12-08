from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeListCostAllocationTagsRequest(str, Enum):
    """The type of CostAllocationTag object that are returned for this request. The AWSGenerated type tags are tags that
    Amazon Web Services defines and applies to support Amazon Web Services resources for cost allocation purposes. The
    UserDefined type tags are tags that you define, create, and apply to resources."""

    AWS_GENERATED = "AWSGenerated"
    USER_DEFINED = "UserDefined"

    __str__ = str.__str__


TypeListCostAllocationTagsRequestOrStr: TypeAlias = Annotated[
    TypeListCostAllocationTagsRequest | str, open_enum_validator(TypeListCostAllocationTagsRequest)
]
