from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rds_db_instance_configuration import RdsDbInstanceConfiguration, RdsDbInstanceConfigurationDict
from .resource_cost_calculation import ResourceCostCalculation, ResourceCostCalculationDict


class RdsDbInstance(SdkBaseModel):
    configuration: Optional[RdsDbInstanceConfiguration] = UNSET
    cost_calculation: Optional[ResourceCostCalculation] = Field(default=UNSET, alias="costCalculation")


class RdsDbInstanceDict(TypedDict):
    configuration: NotRequired[RdsDbInstanceConfigurationDict]
    cost_calculation: NotRequired[ResourceCostCalculationDict]
