from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetExport(str, Enum):
    AWS_BILLING_AND_COST_MANAGEMENT_DATA_EXPORTS_GET_EXPORT = "AWSBillingAndCostManagementDataExports.GetExport"

    __str__ = str.__str__


XAmzTargetGetExportOrStr: TypeAlias = Annotated[XAmzTargetGetExport | str, open_enum_validator(XAmzTargetGetExport)]
