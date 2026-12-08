from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dynamo_db_reserved_capacity_configuration import (
    DynamoDbReservedCapacityConfiguration,
    DynamoDbReservedCapacityConfigurationDict,
)
from .reserved_instances_cost_calculation import ReservedInstancesCostCalculation, ReservedInstancesCostCalculationDict


class DynamoDbReservedCapacity(SdkBaseModel):
    configuration: Optional[DynamoDbReservedCapacityConfiguration] = UNSET
    cost_calculation: Optional[ReservedInstancesCostCalculation] = Field(default=UNSET, alias="costCalculation")


class DynamoDbReservedCapacityDict(TypedDict):
    configuration: NotRequired[DynamoDbReservedCapacityConfigurationDict]
    cost_calculation: NotRequired[ReservedInstancesCostCalculationDict]
