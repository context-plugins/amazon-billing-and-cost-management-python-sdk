from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EinvoiceDeliveryPreferenceStatus(str, Enum):
    """The updated status of the e-invoice delivery preference."""

    PENDING_VERIFICATION = "PENDING_VERIFICATION"
    VALIDATED = "VALIDATED"
    TEST_INITIALIZED = "TEST_INITIALIZED"
    TEST_INITIALIZATION_FAILED = "TEST_INITIALIZATION_FAILED"
    TEST_FAILED = "TEST_FAILED"
    ACTIVE = "ACTIVE"
    SUSPENDED = "SUSPENDED"

    __str__ = str.__str__


EinvoiceDeliveryPreferenceStatusOrStr: TypeAlias = Annotated[
    EinvoiceDeliveryPreferenceStatus | str, open_enum_validator(EinvoiceDeliveryPreferenceStatus)
]
