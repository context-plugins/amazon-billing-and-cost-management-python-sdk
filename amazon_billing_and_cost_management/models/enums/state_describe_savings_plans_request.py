from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateDescribeSavingsPlansRequest(str, Enum):
    PAYMENT_PENDING = "payment-pending"
    PAYMENT_FAILED = "payment-failed"
    ACTIVE = "active"
    RETIRED = "retired"
    QUEUED = "queued"
    QUEUED_DELETED = "queued-deleted"
    PENDING_RETURN = "pending-return"
    RETURNED = "returned"

    __str__ = str.__str__


StateDescribeSavingsPlansRequestOrStr: TypeAlias = Annotated[
    StateDescribeSavingsPlansRequest | str, open_enum_validator(StateDescribeSavingsPlansRequest)
]
