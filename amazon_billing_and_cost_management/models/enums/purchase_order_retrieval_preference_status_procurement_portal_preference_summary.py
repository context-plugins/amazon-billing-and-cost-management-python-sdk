from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PurchaseOrderRetrievalPreferenceStatusProcurementPortalPreferenceSummary(str, Enum):
    """The current status of the purchase order retrieval preference in this summary."""

    PENDING_VERIFICATION = "PENDING_VERIFICATION"
    VALIDATED = "VALIDATED"
    TEST_INITIALIZED = "TEST_INITIALIZED"
    TEST_INITIALIZATION_FAILED = "TEST_INITIALIZATION_FAILED"
    TEST_FAILED = "TEST_FAILED"
    ACTIVE = "ACTIVE"
    SUSPENDED = "SUSPENDED"

    __str__ = str.__str__


PurchaseOrderRetrievalPreferenceStatusProcurementPortalPreferenceSummaryOrStr: TypeAlias = Annotated[
    PurchaseOrderRetrievalPreferenceStatusProcurementPortalPreferenceSummary | str,
    open_enum_validator(PurchaseOrderRetrievalPreferenceStatusProcurementPortalPreferenceSummary),
]
