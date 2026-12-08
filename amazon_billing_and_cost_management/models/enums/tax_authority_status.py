from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TaxAuthorityStatus(str, Enum):
    """The current status of an invoice as reported to the tax authority. This captures scenarios where an invoice may
    be cancelled after issuance."""

    ISSUED = "ISSUED"
    CANCELLED = "CANCELLED"

    __str__ = str.__str__


TaxAuthorityStatusOrStr: TypeAlias = Annotated[TaxAuthorityStatus | str, open_enum_validator(TaxAuthorityStatus)]
