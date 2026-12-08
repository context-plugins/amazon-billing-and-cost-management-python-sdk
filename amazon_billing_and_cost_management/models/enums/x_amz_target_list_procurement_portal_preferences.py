from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListProcurementPortalPreferences(str, Enum):
    INVOICING_LIST_PROCUREMENT_PORTAL_PREFERENCES = "Invoicing.ListProcurementPortalPreferences"

    __str__ = str.__str__


XAmzTargetListProcurementPortalPreferencesOrStr: TypeAlias = Annotated[
    XAmzTargetListProcurementPortalPreferences | str, open_enum_validator(XAmzTargetListProcurementPortalPreferences)
]
