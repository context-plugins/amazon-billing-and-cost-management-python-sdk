from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BudgetType(str, Enum):
    """Specifies whether this budget tracks costs, usage, RI utilization, RI coverage, Savings Plans utilization, or
    Savings Plans coverage."""

    USAGE = "USAGE"
    COST = "COST"
    RI_UTILIZATION = "RI_UTILIZATION"
    RI_COVERAGE = "RI_COVERAGE"
    SAVINGS_PLANS_UTILIZATION = "SAVINGS_PLANS_UTILIZATION"
    SAVINGS_PLANS_COVERAGE = "SAVINGS_PLANS_COVERAGE"

    __str__ = str.__str__


BudgetTypeOrStr: TypeAlias = Annotated[BudgetType | str, open_enum_validator(BudgetType)]
