from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteExport(str, Enum):
    AWS_BILLING_AND_COST_MANAGEMENT_DATA_EXPORTS_DELETE_EXPORT = "AWSBillingAndCostManagementDataExports.DeleteExport"

    __str__ = str.__str__


XAmzTargetDeleteExportOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteExport | str, open_enum_validator(XAmzTargetDeleteExport)
]
