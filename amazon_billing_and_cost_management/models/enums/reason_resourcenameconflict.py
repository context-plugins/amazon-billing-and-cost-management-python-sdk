from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReasonResourcenameconflict(str, Enum):
    """Reason for the inconsistent state."""

    RESOURCE_NAME_CONFLICT = "RESOURCE_NAME_CONFLICT"
    PRICING_RULE_IN_PRICING_PLAN_CONFLICT = "PRICING_RULE_IN_PRICING_PLAN_CONFLICT"
    PRICING_PLAN_ATTACHED_TO_BILLING_GROUP_DELETE_CONFLICT = "PRICING_PLAN_ATTACHED_TO_BILLING_GROUP_DELETE_CONFLICT"
    PRICING_PLAN_REFERENCED_BY_PREFERENCE_DELETE_CONFLICT = "PRICING_PLAN_REFERENCED_BY_PREFERENCE_DELETE_CONFLICT"
    PRICING_RULE_ATTACHED_TO_PRICING_PLAN_DELETE_CONFLICT = "PRICING_RULE_ATTACHED_TO_PRICING_PLAN_DELETE_CONFLICT"
    WRITE_CONFLICT_RETRY = "WRITE_CONFLICT_RETRY"

    __str__ = str.__str__


ReasonResourcenameconflictOrStr: TypeAlias = Annotated[
    ReasonResourcenameconflict | str, open_enum_validator(ReasonResourcenameconflict)
]
