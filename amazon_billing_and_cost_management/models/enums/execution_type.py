from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExecutionType(str, Enum):
    """The type of execution."""

    APPROVE_BUDGET_ACTION = "APPROVE_BUDGET_ACTION"
    RETRY_BUDGET_ACTION = "RETRY_BUDGET_ACTION"
    REVERSE_BUDGET_ACTION = "REVERSE_BUDGET_ACTION"
    RESET_BUDGET_ACTION = "RESET_BUDGET_ACTION"

    __str__ = str.__str__


ExecutionTypeOrStr: TypeAlias = Annotated[ExecutionType | str, open_enum_validator(ExecutionType)]
