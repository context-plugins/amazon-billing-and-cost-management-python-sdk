from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateExport(str, Enum):
    AWS_BILLING_AND_COST_MANAGEMENT_DATA_EXPORTS_UPDATE_EXPORT = "AWSBillingAndCostManagementDataExports.UpdateExport"

    __str__ = str.__str__


XAmzTargetUpdateExportOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateExport | str, open_enum_validator(XAmzTargetUpdateExport)
]
