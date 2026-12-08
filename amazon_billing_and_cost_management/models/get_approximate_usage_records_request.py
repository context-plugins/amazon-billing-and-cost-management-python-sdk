from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.approximation_dimension import ApproximationDimensionOrStr
from .enums.granularity_aws_cost_explorer_service_operations_api import (
    GranularityAwsCostExplorerServiceOperationsApiOrStr,
)


class GetApproximateUsageRecordsRequest(SdkBaseModel):
    granularity: GranularityAwsCostExplorerServiceOperationsApiOrStr = Field(alias="Granularity")
    """How granular you want the data to be. You can enable data at hourly or daily granularity."""

    services: Optional[list[str]] = Field(default=UNSET, alias="Services")
    """The service metadata for the service or services you want to query. If not specified, all elements are
    returned."""

    approximation_dimension: ApproximationDimensionOrStr = Field(alias="ApproximationDimension")
    """The service to evaluate for the usage records. You can choose resource-level data at daily granularity, or hourly
    granularity with or without resource-level data."""


class GetApproximateUsageRecordsRequestDict(TypedDict):
    granularity: GranularityAwsCostExplorerServiceOperationsApiOrStr
    services: NotRequired[list[str]]
    approximation_dimension: ApproximationDimensionOrStr
