from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.component import ComponentOrStr
from .enums.status_aws_cost_explorer_service_cost_categories_api import (
    StatusAwsCostExplorerServiceCostCategoriesApiOrStr,
)


class CostCategoryProcessingStatus(SdkBaseModel):
    component: Optional[ComponentOrStr] = Field(default=UNSET, alias="Component")
    """The Cost Management product name of the applied status."""

    status: Optional[StatusAwsCostExplorerServiceCostCategoriesApiOrStr] = Field(default=UNSET, alias="Status")
    """The process status for a specific cost category."""


class CostCategoryProcessingStatusDict(TypedDict):
    component: NotRequired[ComponentOrStr]
    status: NotRequired[StatusAwsCostExplorerServiceCostCategoriesApiOrStr]
