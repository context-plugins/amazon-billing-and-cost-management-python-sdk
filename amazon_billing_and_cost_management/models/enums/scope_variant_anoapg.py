from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScopeVariantAnoapg(str, Enum):
    """The scope of pricing rule that indicates if it's globally applicable, or it's service-specific."""

    GLOBAL = "GLOBAL"
    SERVICE = "SERVICE"
    BILLING_ENTITY = "BILLING_ENTITY"
    SKU = "SKU"

    __str__ = str.__str__


ScopeVariantAnoapgOrStr: TypeAlias = Annotated[ScopeVariantAnoapg | str, open_enum_validator(ScopeVariantAnoapg)]
