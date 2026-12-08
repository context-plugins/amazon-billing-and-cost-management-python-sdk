from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Scope(str, Enum):
    """The scope of pricing rule that indicates if it is globally applicable, or if it is service-specific."""

    GLOBAL = "GLOBAL"
    SERVICE = "SERVICE"
    BILLING_ENTITY = "BILLING_ENTITY"
    SKU = "SKU"

    __str__ = str.__str__


ScopeOrStr: TypeAlias = Annotated[Scope | str, open_enum_validator(Scope)]
