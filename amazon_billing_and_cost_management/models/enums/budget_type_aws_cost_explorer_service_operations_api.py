from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BudgetTypeAwsCostExplorerServiceOperationsApi(str, Enum):
    USAGE = "USAGE"
    COST = "COST"
    RI_UTILIZATION = "RI_UTILIZATION"
    RI_COVERAGE = "RI_COVERAGE"
    SAVINGS_PLANS_UTILIZATION = "SAVINGS_PLANS_UTILIZATION"
    SAVINGS_PLANS_COVERAGE = "SAVINGS_PLANS_COVERAGE"

    __str__ = str.__str__


BudgetTypeAwsCostExplorerServiceOperationsApiOrStr: TypeAlias = Annotated[
    BudgetTypeAwsCostExplorerServiceOperationsApi | str,
    open_enum_validator(BudgetTypeAwsCostExplorerServiceOperationsApi),
]
