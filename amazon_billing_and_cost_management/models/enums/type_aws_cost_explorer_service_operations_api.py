from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAwsCostExplorerServiceOperationsApi(str, Enum):
    """The type of filter that you want to use. Valid values are: TERM_MATCH: Returns only products that match both the
    given filter field and the given value. EQUALS: Returns products that have a field value exactly matching the
    provided value. CONTAINS: Returns products where the field value contains the provided value as a substring. ANY_OF:
    Returns products where the field value is any of the provided values. NONE_OF: Returns products where the field
    value is not any of the provided values."""

    TERM_MATCH = "TERM_MATCH"
    EQUALS = "EQUALS"
    CONTAINS = "CONTAINS"
    ANY_OF = "ANY_OF"
    NONE_OF = "NONE_OF"

    __str__ = str.__str__


TypeAwsCostExplorerServiceOperationsApiOrStr: TypeAlias = Annotated[
    TypeAwsCostExplorerServiceOperationsApi | str, open_enum_validator(TypeAwsCostExplorerServiceOperationsApi)
]
