from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListTables(str, Enum):
    AWS_BILLING_AND_COST_MANAGEMENT_DATA_EXPORTS_LIST_TABLES = "AWSBillingAndCostManagementDataExports.ListTables"

    __str__ = str.__str__


XAmzTargetListTablesOrStr: TypeAlias = Annotated[XAmzTargetListTables | str, open_enum_validator(XAmzTargetListTables)]
