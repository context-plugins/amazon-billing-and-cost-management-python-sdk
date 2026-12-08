from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionSubType(str, Enum):
    """The action subType."""

    STOP_EC2_INSTANCES = "STOP_EC2_INSTANCES"
    STOP_RDS_INSTANCES = "STOP_RDS_INSTANCES"

    __str__ = str.__str__


ActionSubTypeOrStr: TypeAlias = Annotated[ActionSubType | str, open_enum_validator(ActionSubType)]
