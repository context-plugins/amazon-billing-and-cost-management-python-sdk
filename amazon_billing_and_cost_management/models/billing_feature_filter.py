from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name_aws_cost_explorer_service_operations_api import NameAwsCostExplorerServiceOperationsApiOrStr


class BillingFeatureFilter(SdkBaseModel):
    name: Optional[NameAwsCostExplorerServiceOperationsApiOrStr] = UNSET
    """The filter name. Currently the only supported value is PREFERENCE_KEY."""

    value: Optional[list[str]] = UNSET
    """The filter values to match. For PREFERENCE_KEY, supply 1 to 10 preference key values to match."""


class BillingFeatureFilterDict(TypedDict):
    name: NotRequired[NameAwsCostExplorerServiceOperationsApiOrStr]
    value: NotRequired[list[str]]
