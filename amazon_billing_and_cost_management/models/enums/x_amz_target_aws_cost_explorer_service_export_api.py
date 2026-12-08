from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCostExplorerServiceExportApi(str, Enum):
    AWS_BILLING_AND_COST_MANAGEMENT_DATA_EXPORTS_CREATE_EXPORT = "AWSBillingAndCostManagementDataExports.CreateExport"

    __str__ = str.__str__


XAmzTargetAwsCostExplorerServiceExportApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCostExplorerServiceExportApi | str, open_enum_validator(XAmzTargetAwsCostExplorerServiceExportApi)
]
