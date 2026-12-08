from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .action_aws_cost_explorer_service_operations_api import (
    ActionAwsCostExplorerServiceOperationsApi,
    ActionAwsCostExplorerServiceOperationsApiDict,
)


class ActionHistoryDetails(SdkBaseModel):
    message: str = Field(alias="Message")
    action: ActionAwsCostExplorerServiceOperationsApi = Field(alias="Action")


class ActionHistoryDetailsDict(TypedDict):
    message: str
    action: ActionAwsCostExplorerServiceOperationsApiDict
