from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttestationStatus(str, Enum):
    """The current status of the attestation. Valid values are PENDING_REVIEW, PENDING_C_LEVEL_APPROVAL,
    PENDING_CANCELLATION, REJECTED, CANCELLED, and DISBURSED. The values DISBURSED, REJECTED, and CANCELLED are
    terminal. The other values indicate the attestation is still in progress."""

    PENDING_REVIEW = "PENDING_REVIEW"
    PENDING_C_LEVEL_APPROVAL = "PENDING_C_LEVEL_APPROVAL"
    PENDING_CANCELLATION = "PENDING_CANCELLATION"
    REJECTED = "REJECTED"
    CANCELLED = "CANCELLED"
    DISBURSED = "DISBURSED"

    __str__ = str.__str__


AttestationStatusOrStr: TypeAlias = Annotated[AttestationStatus | str, open_enum_validator(AttestationStatus)]
