from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetExecution(str, Enum):
    AWS_BILLING_AND_COST_MANAGEMENT_DATA_EXPORTS_GET_EXECUTION = "AWSBillingAndCostManagementDataExports.GetExecution"

    __str__ = str.__str__


XAmzTargetGetExecutionOrStr: TypeAlias = Annotated[
    XAmzTargetGetExecution | str, open_enum_validator(XAmzTargetGetExecution)
]
