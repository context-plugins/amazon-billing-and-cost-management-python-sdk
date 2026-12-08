from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EinvoiceDeliveryPreferenceStatusAwsCostExplorerServiceProcurementPortalPreferenceApi(str, Enum):
    """The current status of the e-invoice delivery preference."""

    PENDING_VERIFICATION = "PENDING_VERIFICATION"
    VALIDATED = "VALIDATED"
    TEST_INITIALIZED = "TEST_INITIALIZED"
    TEST_INITIALIZATION_FAILED = "TEST_INITIALIZATION_FAILED"
    TEST_FAILED = "TEST_FAILED"
    ACTIVE = "ACTIVE"
    SUSPENDED = "SUSPENDED"

    __str__ = str.__str__


EinvoiceDeliveryPreferenceStatusAwsCostExplorerServiceProcurementPortalPreferenceApiOrStr: TypeAlias = Annotated[
    EinvoiceDeliveryPreferenceStatusAwsCostExplorerServiceProcurementPortalPreferenceApi | str,
    open_enum_validator(EinvoiceDeliveryPreferenceStatusAwsCostExplorerServiceProcurementPortalPreferenceApi),
]
