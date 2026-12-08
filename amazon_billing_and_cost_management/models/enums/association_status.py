from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AssociationStatus(str, Enum):
    """Indicates whether the contract is currently associated with your account. Valid values are ASSOCIATED and
    NOT_ASSOCIATED. ASSOCIATED means the contract is associated with your account. NOT_ASSOCIATED means the contract is
    not associated with your account."""

    ASSOCIATED = "ASSOCIATED"
    NOT_ASSOCIATED = "NOT_ASSOCIATED"

    __str__ = str.__str__


AssociationStatusOrStr: TypeAlias = Annotated[AssociationStatus | str, open_enum_validator(AssociationStatus)]
