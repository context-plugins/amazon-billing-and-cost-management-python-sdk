from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetTable(str, Enum):
    AWS_BILLING_AND_COST_MANAGEMENT_DATA_EXPORTS_GET_TABLE = "AWSBillingAndCostManagementDataExports.GetTable"

    __str__ = str.__str__


XAmzTargetGetTableOrStr: TypeAlias = Annotated[XAmzTargetGetTable | str, open_enum_validator(XAmzTargetGetTable)]
