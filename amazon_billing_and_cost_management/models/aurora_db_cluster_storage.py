from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aurora_db_cluster_storage_configuration import (
    AuroraDbClusterStorageConfiguration,
    AuroraDbClusterStorageConfigurationDict,
)
from .resource_cost_calculation import ResourceCostCalculation, ResourceCostCalculationDict


class AuroraDbClusterStorage(SdkBaseModel):
    configuration: Optional[AuroraDbClusterStorageConfiguration] = UNSET
    cost_calculation: Optional[ResourceCostCalculation] = Field(default=UNSET, alias="costCalculation")


class AuroraDbClusterStorageDict(TypedDict):
    configuration: NotRequired[AuroraDbClusterStorageConfigurationDict]
    cost_calculation: NotRequired[ResourceCostCalculationDict]
