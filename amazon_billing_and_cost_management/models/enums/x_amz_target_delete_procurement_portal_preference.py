from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteProcurementPortalPreference(str, Enum):
    INVOICING_DELETE_PROCUREMENT_PORTAL_PREFERENCE = "Invoicing.DeleteProcurementPortalPreference"

    __str__ = str.__str__


XAmzTargetDeleteProcurementPortalPreferenceOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteProcurementPortalPreference | str, open_enum_validator(XAmzTargetDeleteProcurementPortalPreference)
]
