from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameAwsCostExplorerServiceOperationsApi(str, Enum):
    """The filter name. Currently the only supported value is PREFERENCE_KEY."""

    PREFERENCE_KEY = "PREFERENCE_KEY"

    __str__ = str.__str__


NameAwsCostExplorerServiceOperationsApiOrStr: TypeAlias = Annotated[
    NameAwsCostExplorerServiceOperationsApi | str, open_enum_validator(NameAwsCostExplorerServiceOperationsApi)
]
