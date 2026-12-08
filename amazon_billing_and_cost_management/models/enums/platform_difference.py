from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PlatformDifference(str, Enum):
    HYPERVISOR = "HYPERVISOR"
    NETWORK_INTERFACE = "NETWORK_INTERFACE"
    STORAGE_INTERFACE = "STORAGE_INTERFACE"
    INSTANCE_STORE_AVAILABILITY = "INSTANCE_STORE_AVAILABILITY"
    VIRTUALIZATION_TYPE = "VIRTUALIZATION_TYPE"

    __str__ = str.__str__


PlatformDifferenceOrStr: TypeAlias = Annotated[PlatformDifference | str, open_enum_validator(PlatformDifference)]
