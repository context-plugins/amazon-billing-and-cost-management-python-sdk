from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameAwsCostExplorerServiceBillScenarioUsageModificationApi(str, Enum):
    """The name of the filter attribute."""

    USAGE_ACCOUNT_ID = "USAGE_ACCOUNT_ID"
    SERVICE_CODE = "SERVICE_CODE"
    USAGE_TYPE = "USAGE_TYPE"
    OPERATION = "OPERATION"
    LOCATION = "LOCATION"
    USAGE_GROUP = "USAGE_GROUP"
    HISTORICAL_USAGE_ACCOUNT_ID = "HISTORICAL_USAGE_ACCOUNT_ID"
    HISTORICAL_SERVICE_CODE = "HISTORICAL_SERVICE_CODE"
    HISTORICAL_USAGE_TYPE = "HISTORICAL_USAGE_TYPE"
    HISTORICAL_OPERATION = "HISTORICAL_OPERATION"
    HISTORICAL_LOCATION = "HISTORICAL_LOCATION"

    __str__ = str.__str__


NameAwsCostExplorerServiceBillScenarioUsageModificationApiOrStr: TypeAlias = Annotated[
    NameAwsCostExplorerServiceBillScenarioUsageModificationApi | str,
    open_enum_validator(NameAwsCostExplorerServiceBillScenarioUsageModificationApi),
]
