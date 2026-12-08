from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContractRestriction(str, Enum):
    ATTESTATION_SELF_SERVICE_BLOCKED = "ATTESTATION_SELF_SERVICE_BLOCKED"

    __str__ = str.__str__


ContractRestrictionOrStr: TypeAlias = Annotated[ContractRestriction | str, open_enum_validator(ContractRestriction)]
