from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Unit(str, Enum):
    """The unit."""

    HRS = "Hrs"
    LAMBDA_GB_SECOND = "Lambda-GB-Second"
    REQUEST = "Request"
    ACU_HR = "ACU-Hr"
    READ_REQUEST_UNITS = "ReadRequestUnits"
    WRITE_REQUEST_UNITS = "WriteRequestUnits"
    READ_CAPACITY_UNIT_HRS = "ReadCapacityUnit-Hrs"
    WRITE_CAPACITY_UNIT_HRS = "WriteCapacityUnit-Hrs"
    REPLICATED_WRITE_REQUEST_UNITS = "ReplicatedWriteRequestUnits"
    REPLICATED_WRITE_CAPACITY_UNIT_HRS = "ReplicatedWriteCapacityUnit-Hrs"
    GB_HOURS = "GB-Hours"
    DPU = "DPU"
    ELASTI_CACHE_PROCESSING_UNIT = "ElastiCacheProcessingUnit"
    DCU_HR = "DCU-Hr"
    NCU_HR = "NCU-hr"
    OCU_HOURS = "OCU-hours"
    JOBS = "Jobs"

    __str__ = str.__str__


UnitOrStr: TypeAlias = Annotated[Unit | str, open_enum_validator(Unit)]
