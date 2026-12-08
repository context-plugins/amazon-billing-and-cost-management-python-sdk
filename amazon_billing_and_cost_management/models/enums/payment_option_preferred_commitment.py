from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PaymentOptionPreferredCommitment(str, Enum):
    """The preferred upfront payment structure for commitments. If the value is null, it will default to AllUpfront
    (highest savings) where applicable."""

    ALL_UPFRONT = "AllUpfront"
    PARTIAL_UPFRONT = "PartialUpfront"
    NO_UPFRONT = "NoUpfront"

    __str__ = str.__str__


PaymentOptionPreferredCommitmentOrStr: TypeAlias = Annotated[
    PaymentOptionPreferredCommitment | str, open_enum_validator(PaymentOptionPreferredCommitment)
]
