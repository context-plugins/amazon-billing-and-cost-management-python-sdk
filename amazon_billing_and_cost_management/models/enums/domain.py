from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Domain(str, Enum):
    """The billing domain for this segment. The following values are valid: PRO_FORMA - Data shaped by Billing Conductor
    that doesn't reflect the final charges owed to Amazon Web Services. BILLABLE - Data that represents the final
    charges owed to Amazon Web Services."""

    BILLABLE = "BILLABLE"
    PRO_FORMA = "PRO_FORMA"

    __str__ = str.__str__


DomainOrStr: TypeAlias = Annotated[Domain | str, open_enum_validator(Domain)]
