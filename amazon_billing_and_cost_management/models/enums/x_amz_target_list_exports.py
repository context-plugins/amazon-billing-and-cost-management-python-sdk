from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListExports(str, Enum):
    AWS_BILLING_AND_COST_MANAGEMENT_DATA_EXPORTS_LIST_EXPORTS = "AWSBillingAndCostManagementDataExports.ListExports"

    __str__ = str.__str__


XAmzTargetListExportsOrStr: TypeAlias = Annotated[
    XAmzTargetListExports | str, open_enum_validator(XAmzTargetListExports)
]
