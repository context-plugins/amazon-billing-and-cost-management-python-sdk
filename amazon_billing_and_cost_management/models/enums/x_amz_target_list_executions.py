from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListExecutions(str, Enum):
    AWS_BILLING_AND_COST_MANAGEMENT_DATA_EXPORTS_LIST_EXECUTIONS = "AWSBillingAndCostManagementDataExports.ListExecutions"

    __str__ = str.__str__


XAmzTargetListExecutionsOrStr: TypeAlias = Annotated[
    XAmzTargetListExecutions | str, open_enum_validator(XAmzTargetListExecutions)
]
