from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rds_db_instance_storage_configuration import (
    RdsDbInstanceStorageConfiguration,
    RdsDbInstanceStorageConfigurationDict,
)
from .resource_cost_calculation import ResourceCostCalculation, ResourceCostCalculationDict


class RdsDbInstanceStorage(SdkBaseModel):
    configuration: Optional[RdsDbInstanceStorageConfiguration] = UNSET
    cost_calculation: Optional[ResourceCostCalculation] = Field(default=UNSET, alias="costCalculation")


class RdsDbInstanceStorageDict(TypedDict):
    configuration: NotRequired[RdsDbInstanceStorageConfigurationDict]
    cost_calculation: NotRequired[ResourceCostCalculationDict]
