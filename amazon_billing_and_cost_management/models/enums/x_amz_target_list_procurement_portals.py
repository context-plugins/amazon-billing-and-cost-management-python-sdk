from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListProcurementPortals(str, Enum):
    INVOICING_LIST_PROCUREMENT_PORTALS = "Invoicing.ListProcurementPortals"

    __str__ = str.__str__


XAmzTargetListProcurementPortalsOrStr: TypeAlias = Annotated[
    XAmzTargetListProcurementPortals | str, open_enum_validator(XAmzTargetListProcurementPortals)
]
