from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PortalName(str, Enum):
    """The name of the procurement portal."""

    SAP_BUSINESS_NETWORK = "SAP_BUSINESS_NETWORK"
    COUPA = "COUPA"

    __str__ = str.__str__


PortalNameOrStr: TypeAlias = Annotated[PortalName | str, open_enum_validator(PortalName)]
