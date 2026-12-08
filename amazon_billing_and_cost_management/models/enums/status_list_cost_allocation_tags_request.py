from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListCostAllocationTagsRequest(str, Enum):
    """The status of cost allocation tag keys that are returned for this request."""

    ACTIVE = "Active"
    INACTIVE = "Inactive"

    __str__ = str.__str__


StatusListCostAllocationTagsRequestOrStr: TypeAlias = Annotated[
    StatusListCostAllocationTagsRequest | str, open_enum_validator(StatusListCostAllocationTagsRequest)
]
