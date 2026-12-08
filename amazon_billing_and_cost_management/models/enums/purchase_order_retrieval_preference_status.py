from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PurchaseOrderRetrievalPreferenceStatus(str, Enum):
    """The updated status of the purchase order retrieval preference."""

    PENDING_VERIFICATION = "PENDING_VERIFICATION"
    VALIDATED = "VALIDATED"
    TEST_INITIALIZED = "TEST_INITIALIZED"
    TEST_INITIALIZATION_FAILED = "TEST_INITIALIZATION_FAILED"
    TEST_FAILED = "TEST_FAILED"
    ACTIVE = "ACTIVE"
    SUSPENDED = "SUSPENDED"

    __str__ = str.__str__


PurchaseOrderRetrievalPreferenceStatusOrStr: TypeAlias = Annotated[
    PurchaseOrderRetrievalPreferenceStatus | str, open_enum_validator(PurchaseOrderRetrievalPreferenceStatus)
]
