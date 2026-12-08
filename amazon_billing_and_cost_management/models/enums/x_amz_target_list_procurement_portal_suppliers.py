from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListProcurementPortalSuppliers(str, Enum):
    INVOICING_LIST_PROCUREMENT_PORTAL_SUPPLIERS = "Invoicing.ListProcurementPortalSuppliers"

    __str__ = str.__str__


XAmzTargetListProcurementPortalSuppliersOrStr: TypeAlias = Annotated[
    XAmzTargetListProcurementPortalSuppliers | str, open_enum_validator(XAmzTargetListProcurementPortalSuppliers)
]
