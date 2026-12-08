from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MonitorDimension(str, Enum):
    """For customer managed monitors, do not specify this field. For Amazon Web Services managed monitors, this field
    controls which cost dimension is automatically analyzed by the monitor. For TAG and COST_CATEGORY dimensions, you
    must also specify MonitorSpecification to configure the specific tag or cost category key to analyze."""

    SERVICE = "SERVICE"
    LINKED_ACCOUNT = "LINKED_ACCOUNT"
    TAG = "TAG"
    COST_CATEGORY = "COST_CATEGORY"

    __str__ = str.__str__


MonitorDimensionOrStr: TypeAlias = Annotated[MonitorDimension | str, open_enum_validator(MonitorDimension)]
