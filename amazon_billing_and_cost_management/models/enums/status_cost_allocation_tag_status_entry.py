from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCostAllocationTagStatusEntry(str, Enum):
    """The status of a cost allocation tag."""

    ACTIVE = "Active"
    INACTIVE = "Inactive"

    __str__ = str.__str__


StatusCostAllocationTagStatusEntryOrStr: TypeAlias = Annotated[
    StatusCostAllocationTagStatusEntry | str, open_enum_validator(StatusCostAllocationTagStatusEntry)
]
