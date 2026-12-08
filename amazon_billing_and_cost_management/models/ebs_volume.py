from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ebs_volume_configuration import EbsVolumeConfiguration, EbsVolumeConfigurationDict
from .resource_cost_calculation import ResourceCostCalculation, ResourceCostCalculationDict


class EbsVolume(SdkBaseModel):
    configuration: Optional[EbsVolumeConfiguration] = UNSET
    cost_calculation: Optional[ResourceCostCalculation] = Field(default=UNSET, alias="costCalculation")


class EbsVolumeDict(TypedDict):
    configuration: NotRequired[EbsVolumeConfigurationDict]
    cost_calculation: NotRequired[ResourceCostCalculationDict]
