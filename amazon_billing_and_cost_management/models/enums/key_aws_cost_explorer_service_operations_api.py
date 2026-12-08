from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KeyAwsCostExplorerServiceOperationsApi(str, Enum):
    """The category to filter on. Valid values are FEATURE for feature type, SEVERITY for severity level, and TYPE for
    recommendation type."""

    FEATURE = "FEATURE"
    SEVERITY = "SEVERITY"
    TYPE = "TYPE"

    __str__ = str.__str__


KeyAwsCostExplorerServiceOperationsApiOrStr: TypeAlias = Annotated[
    KeyAwsCostExplorerServiceOperationsApi | str, open_enum_validator(KeyAwsCostExplorerServiceOperationsApi)
]
